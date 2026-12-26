from pathlib import Path

import pandas as pd


def load_data(folder):
    """Load the four organizational CSV files."""

    folder = Path(folder)

    roster = pd.read_csv(folder / "roster.csv")
    terminations = pd.read_csv(folder / "terminations.csv")
    accounts = pd.read_csv(folder / "accounts.csv")
    access = pd.read_csv(folder / "access.csv")

    return {
        "roster": roster,
        "terminations": terminations,
        "accounts": accounts,
        "access": access,
    }


def correlate_identities(data):
    """Match accounts using person ID, then email."""

    accounts = data["accounts"].copy()
    roster = data["roster"].copy()

    # Normalize identifiers
    for df in (accounts, roster):
        df["person_id"] = (
            df["person_id"].astype("string").str.strip()
            .replace("", pd.NA)
        )

        df["email"] = (
            df["email"].astype("string")
            .str.strip().str.lower()
            .replace("", pd.NA)
        )

    # Exclude missing roster IDs from ID matching
    roster_ids = roster.dropna(subset=["person_id"])

    # Primary matching using person ID
    correlated = accounts.merge(
        roster_ids,
        on="person_id",
        how="left",
        suffixes=("_account", "_roster"),
        indicator=True,
        validate="many_to_one",
    )

    correlated["match_method"] = "unmatched"

    correlated["resolved_person_id"] = correlated["person_id"].where(
        correlated["_merge"] == "both", pd.NA
    )

    correlated.loc[
        correlated["_merge"] == "both",
        "match_method"
    ] = "person_id"

    # Keep only unique, non-empty roster emails
    email_lookup = (
        roster.dropna(subset=["email"])
        .drop_duplicates(subset=["email"], keep=False)
        .set_index("email")
    )

    # Secondary matching using email
    for index in correlated.index[
        correlated["match_method"] == "unmatched"
    ]:
        email = correlated.at[index, "email_account"]

        if pd.notna(email) and email in email_lookup.index:
            person = email_lookup.loc[email]

            for column in roster.columns:
                if column == "email":
                    correlated.at[index, "email_roster"] = email
                elif column != "person_id":
                    correlated.at[index, column] = person[column]

            correlated.at[index, "match_method"] = "email"
            correlated.at[index, "resolved_person_id"] = person["person_id"]

    return correlated


def normalize_data(data):
    """Standardize data types across organizational datasets."""

    normalized = {
        key: df.copy()
        for key, df in data.items()
    }

    # Define date columns
    date_columns = {
        "roster": ["start_date", "end_date"],
        "terminations": ["end_date"],
        "accounts": [
            "created",
            "last_sign_in",
            "password_last_set",
        ],
    }

    # Convert date strings into datetime values
    for dataset, columns in date_columns.items():
        for column in columns:
            normalized[dataset][column] = pd.to_datetime(
                normalized[dataset][column],
                errors="coerce",
            )

    # Define Boolean columns
    boolean_columns = {
        "accounts": [
            "enabled",
            "mfa_registered",
            "is_service_account",
        ],
        "terminations": [
            "offboarding_ticket_closed",
        ],
        "access": ["is_privileged"],
    }

    boolean_map = {
        "yes": True,
        "true": True,
        "1": True,
        "no": False,
        "false": False,
        "0": False,
    }

    # Standardize Boolean values
    for dataset, columns in boolean_columns.items():
        for column in columns:
            normalized[dataset][column] = (
                normalized[dataset][column]
                .astype("string")
                .str.strip()
                .str.lower()
                .map(boolean_map)
                .astype("boolean")
            )

    # Normalize employment status
    normalized["roster"]["status"] = (
        normalized["roster"]["status"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # Normalize account identifiers
    for dataset in ("accounts", "access"):
        normalized[dataset]["upn"] = (
            normalized[dataset]["upn"]
            .astype("string")
            .str.strip()
            .str.lower()
            .replace("", pd.NA)
        )

    return normalized

def enrich_identities(data):
    """Enrich correlated identities with termination and access records."""

    data = normalize_data(data)
    correlated = correlate_identities(data)

    terminations = data["terminations"].copy()
    access = data["access"].copy()

    # Normalize termination identifiers
    terminations["person_id"] = (
        terminations["person_id"]
        .astype("string")
        .str.strip()
        .replace("", pd.NA)
    )

    # Exclude missing identifiers
    terminations = terminations.dropna(subset=["person_id"])

    # Rename columns to avoid naming conflicts
    terminations = terminations.rename(columns={
        "person_id": "resolved_person_id",
        "end_date": "termination_date",
    })

    # Attach termination records
    enriched = correlated.merge(
        terminations,
        on="resolved_person_id",
        how="left",
        validate="many_to_one",
    )

    # Aggregate access records by account
    access_summary = (
        access.dropna(subset=["upn"])
        .groupby("upn")
        .agg(
            assigned_roles=(
                "group_or_role",
                lambda roles: ", ".join(
                    sorted(set(roles.dropna()))
                ),
            ),
            has_privileged_access=(
                "is_privileged",
                lambda values: values.any(skipna=False),
            ),
            role_count=("group_or_role", "nunique"),
        )
        .reset_index()
    )

    # Attach access information
    enriched = enriched.merge(
        access_summary,
        on="upn",
        how="left",
        validate="many_to_one",
    )

    return enriched