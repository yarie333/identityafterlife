import pandas as pd


WARNING_COLUMNS = [
    "dataset",
    "record",
    "field",
    "warning",
]


def validate_data(data, as_of):
    """Identify data quality issues before detection."""

    warnings = []

    assessment_date = pd.Timestamp(as_of).normalize()

    def record(dataset, identifier, field, message):

        warnings.append({
            "dataset": dataset,
            "record": identifier,
            "field": field,
            "warning": message,
        })

    # 1. Validate date fields

    date_columns = {
        "roster": ["start_date", "end_date"],
        "terminations": ["end_date"],
        "accounts": [
            "created",
            "last_sign_in",
            "password_last_set",
        ],
    }

    for dataset, columns in date_columns.items():

        df = data[dataset]

        for column in columns:

            raw = df[column]

            parsed = pd.to_datetime(
                raw,
                errors="coerce",
            )

            supplied = (
                raw.notna()
                & raw.astype("string").str.strip().ne("")
            )

            invalid = supplied & parsed.isna()

            for index in df.index[invalid]:

                record(
                    dataset,
                    index,
                    column,
                    "Invalid date value",
                )

            if column in [
                "last_sign_in",
                "password_last_set",
                "created",
            ]:

                future = parsed.ge(
                    assessment_date + pd.Timedelta(days=1)
                )

                for index in df.index[future]:

                    record(
                        dataset,
                        index,
                        column,
                        "Date occurs after assessment day",
                    )

    # 2. Validate Boolean fields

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

    valid_values = [
        "yes", "no",
        "true", "false",
        "1", "0",
    ]

    for dataset, columns in boolean_columns.items():

        df = data[dataset]

        for column in columns:

            values = (
                df[column]
                .astype("string")
                .str.strip()
                .str.lower()
            )

            invalid = ~values.isin(valid_values)

            for index in df.index[invalid]:

                record(
                    dataset,
                    index,
                    column,
                    "Missing or invalid Boolean value",
                )

    # 3. Identify duplicate identifiers

    unique_fields = {
        "roster": "person_id",
        "terminations": "person_id",
        "accounts": "upn",
    }

    for dataset, column in unique_fields.items():

        df = data[dataset]

        values = (
            df[column]
            .astype("string")
            .str.strip()
            .str.lower()
            .replace("", pd.NA)
        )

        duplicates = (
            values.notna()
            & values.duplicated(keep=False)
        )

        for index in df.index[duplicates]:

            record(
                dataset,
                index,
                column,
                "Duplicate identifier",
            )

    # 4. Identify conflicting departure dates

    roster = data["roster"].copy()
    terminations = data["terminations"].copy()

    for df in (roster, terminations):

        df["person_id"] = (
            df["person_id"]
            .astype("string")
            .str.strip()
            .replace("", pd.NA)
        )

        df["end_date"] = pd.to_datetime(
            df["end_date"],
            errors="coerce",
        )

    comparison = roster.dropna(
        subset=["person_id"]
    ).merge(
        terminations.dropna(subset=["person_id"]),
        on="person_id",
        suffixes=("_roster", "_termination"),
    )

    conflicts = (
        comparison["end_date_roster"].notna()
        & comparison["end_date_termination"].notna()
        & comparison["end_date_roster"].ne(
            comparison["end_date_termination"]
        )
    )

    for _, row in comparison.loc[conflicts].iterrows():

        record(
            "roster/terminations",
            row["person_id"],
            "end_date",
            "Conflicting departure dates",
        )

    return pd.DataFrame(
        warnings,
        columns=WARNING_COLUMNS,
    )