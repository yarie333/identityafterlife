import pandas as pd


FINDING_COLUMNS = [
    "rule_id",
    "upn",
    "finding",
    "evidence",
    "explanation",
]


def get_departure_dates(data):
    """Use termination dates, falling back to roster end dates."""

    return data["termination_date"].combine_first(
        data["end_date"]
    )


def r1_mask(data, as_of):
    """Identify enabled accounts with past departure dates."""

    departure_dates = get_departure_dates(data)

    return (
        data["enabled"].eq(True)
        & departure_dates.notna()
        & departure_dates.lt(pd.Timestamp(as_of))
    ).fillna(False)


def detect_r1(data, as_of):
    """R1: Active account after departure."""

    departure_dates = get_departure_dates(data)

    matches = data.loc[r1_mask(data, as_of)]

    findings = []

    for index, row in matches.iterrows():

        departure_date = departure_dates.loc[index]

        findings.append({
            "rule_id": "R1",
            "upn": row["upn"],
            "finding": "Active account after departure",
            "evidence": (
                f"Account enabled=True; "
                f"departure date={departure_date.date()}"
            ),
            "explanation": (
                "This account remains enabled after "
                "the individual's departure, creating "
                "a risk of unauthorized access."
            ),
        })

    return pd.DataFrame(
        findings,
        columns=FINDING_COLUMNS,
    )

def detect_r2(data, as_of):
    """R2: Sign-in after departure."""

    departure_dates = get_departure_dates(data)

    assessment_date = pd.Timestamp(as_of).normalize()

    mask = (
    departure_dates.notna()
    & departure_dates.lt(assessment_date)
    & data["last_sign_in"].notna()
    & data["last_sign_in"].gt(departure_dates)
    & data["last_sign_in"].lt(
        assessment_date + pd.Timedelta(days=1)
    )
).fillna(False)

    matches = data.loc[mask]

    findings = []

    for index, row in matches.iterrows():

        departure_date = departure_dates.loc[index]
        last_sign_in = row["last_sign_in"]

        days_after_departure = (
            last_sign_in - departure_date
        ).days

        findings.append({
            "rule_id": "R2",
            "upn": row["upn"],
            "finding": "Sign-in after departure",
            "evidence": (
                f"Departure date={departure_date.date()}; "
                f"last sign-in={last_sign_in.date()}; "
                f"days after departure={days_after_departure}"
            ),
            "explanation": (
                "This account recorded sign-in activity "
                "after the individual's departure. "
                "The activity should be investigated "
                "for possible unauthorized access."
            ),
        })

    return pd.DataFrame(
        findings,
        columns=FINDING_COLUMNS,
    )   


def build_findings(data, mask, rule_id, finding,
                   evidence_builder, explanation):
    """Convert matching accounts into structured findings."""

    findings = []

    for index, row in data.loc[mask.fillna(False)].iterrows():

        findings.append({
            "rule_id": rule_id,
            "upn": row["upn"],
            "finding": finding,
            "evidence": evidence_builder(index, row),
            "explanation": explanation,
        })

    return pd.DataFrame(
        findings,
        columns=FINDING_COLUMNS,
    )

def detect_r3(data, as_of):
    """R3: Privileged access retained after departure."""

    departure_dates = get_departure_dates(data)

    mask = (
        departure_dates.notna()
        & departure_dates.lt(pd.Timestamp(as_of))
        & data["has_privileged_access"].eq(True)
    )

    return build_findings(
        data,
        mask,
        "R3",
        "Privileged access retained",
        lambda index, row: (
            f"Departure date={departure_dates.loc[index].date()}; "
            f"assigned roles={row['assigned_roles']}; "
            f"privileged access=True"
        ),
        (
            "This departed individual retains privileged "
            "access that should be reviewed and removed "
            "where no longer authorized."
        ),
    )

def detect_r4(data, as_of):
    """R4: Disabled account retains access or paid licenses."""

    licenses = (
        data["license"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    paid_license = licenses.isin(["microsoft 365"])

    has_memberships = data["role_count"].gt(0)

    mask = (
        data["enabled"].eq(False)
        & (has_memberships | paid_license)
    )

    return build_findings(
        data,
        mask,
        "R4",
        "Leftover memberships or licenses",
        lambda index, row: (
            f"Account enabled=False; "
            f"license={row['license']}; "
            f"assigned roles={row['assigned_roles']}"
        ),
        (
            "This disabled account retains memberships "
            "or a paid license. Review residual access "
            "and unnecessary licensing costs."
        ),
    )

def detect_r5(data, as_of):
    """R5: Account has no matching roster identity."""

    mask = (
        data["match_method"].eq("unmatched")
        & data["is_service_account"].eq(False)
    )

    return build_findings(
        data,
        mask,
        "R5",
        "Orphaned account",
        lambda index, row: (
            f"Identity match={row['match_method']}; "
            f"service account={row['is_service_account']}; "
            f"enabled={row['enabled']}"
        ),
        (
            "This account cannot be matched to a known "
            "roster identity and is not declared as a "
            "service account. Its ownership and business "
            "purpose should be investigated."
        ),
    )

def detect_r6(data, as_of):
    """R6: Lingering account has no registered MFA."""

    mask = (
        r1_mask(data, as_of)
        & data["mfa_registered"].eq(False)
    )

    return build_findings(
        data,
        mask,
        "R6",
        "No MFA on a lingering account",
        lambda index, row: (
            f"Account enabled={row['enabled']}; "
            f"MFA registered={row['mfa_registered']}"
        ),
        (
            "This account remains enabled after departure "
            "and has no registered MFA, increasing its "
            "exposure to credential-based attacks."
        ),
    )

def detect_r7(data, as_of):
    """R7: Lingering account password unchanged."""

    departure_dates = get_departure_dates(data)

    mask = (
        r1_mask(data, as_of)
        & data["password_last_set"].notna()
        & data["password_last_set"].lt(departure_dates)
    )

    return build_findings(
        data,
        mask,
        "R7",
        "Password unchanged since departure",
        lambda index, row: (
            f"Departure date={departure_dates.loc[index].date()}; "
            f"password last set={row['password_last_set'].date()}"
        ),
        (
            "This account remains enabled and its password "
            "was last set before the individual's departure. "
            "Previously known credentials may remain usable."
        ),
    )

def detect_r8(data, as_of):
    """R8: Inactive non-employee with no end date."""

    assessment_date = pd.Timestamp(as_of).normalize()

    person_types = (
        data["person_type"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    departure_dates = get_departure_dates(data)

    inactive_days = (
        assessment_date
        - data["last_sign_in"].dt.normalize()
    ).dt.days

    mask = (
        person_types.isin([
            "contractor",
            "intern",
            "volunteer",
        ])
        & departure_dates.isna()
        & data["last_sign_in"].notna()
        & inactive_days.ge(90)
    )

    return build_findings(
        data,
        mask,
        "R8",
        "Open-ended inactive non-employee",
        lambda index, row: (
            f"Person type={row['person_type']}; "
            f"end date=missing; "
            f"last sign-in={row['last_sign_in'].date()}; "
            f"inactive days={inactive_days.loc[index]}"
        ),
        (
            "This non-employee has no recorded end date "
            "and has been inactive for at least 90 days. "
            "Review whether continued access is necessary."
        ),
    )

def run_detection(data, as_of=None):
    """Run all eight identity security detection rules."""

    if as_of is None:
        as_of = pd.Timestamp.today().normalize()

    rules = [
        detect_r1,
        detect_r2,
        detect_r3,
        detect_r4,
        detect_r5,
        detect_r6,
        detect_r7,
        detect_r8,
    ]

    results = [
        rule(data, as_of)
        for rule in rules
    ]

    findings = pd.concat(
        results,
        ignore_index=True,
    )

    return findings