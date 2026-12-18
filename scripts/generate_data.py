from pathlib import Path
import pandas as pd
from faker import Faker

import random
from datetime import date, timedelta

fake = Faker()
Faker.seed(42)

random.seed(42)

REFERENCE_DATE = date(2026, 12, 17)

ANSWER_KEY = []

# Define project directories
BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATE_DIR = BASE_DIR / "data" / "templates"
SYNTHETIC_DIR = BASE_DIR / "data" / "synthetic"

TEMPLATE_DIR.mkdir(parents=True, exist_ok=True)
SYNTHETIC_DIR.mkdir(parents=True, exist_ok=True)

# Define the four input schemas
SCHEMAS = {
    "roster": [
        "person_id",
        "name",
        "email",
        "person_type",
        "department",
        "start_date",
        "end_date",
        "status"
    ],

    "terminations": [
        "person_id",
        "end_date",
        "offboarding_ticket_closed"
    ],

    "accounts": [
        "upn",
        "person_id",
        "email",
        "system",
        "enabled",
        "created",
        "last_sign_in",
        "password_last_set",
        "mfa_registered",
        "license",
        "is_service_account"
    ],

    "access": [
        "upn",
        "group_or_role",
        "is_privileged"
    ]
}


def create_templates():
    for filename, columns in SCHEMAS.items():
        df = pd.DataFrame(columns=columns)
        df.to_csv(
            TEMPLATE_DIR / f"{filename}.csv",
            index=False
        )
        print(f"Created template: {filename}.csv")

def plant_weaknesses(org_name, roster, terminations,
                     accounts, access):

    if org_name == "nonprofit":
        return

    def record(rule_id, account, description):
        ANSWER_KEY.append({
            "organization": org_name,
            "rule_id": rule_id,
            "upn": account["upn"],
            "description": description
        })

    # Tutoring: typical gaps
    # Clinic: severe gaps
    lingering_count = 2 if org_name == "tutoring" else 10
    privileged_count = 1 if org_name == "tutoring" else 8
    signin_count = 1 if org_name == "tutoring" else 7

    # R1, R6 and R7
    for i in range(lingering_count):
        account = accounts[i]

        account["enabled"] = "yes"
        account["mfa_registered"] = "no"
        account["license"] = "Microsoft 365"

        terminations[i]["offboarding_ticket_closed"] = "no"

        record("R1", account,
               "Account remains enabled after departure")

        record("R6", account,
               "Lingering account has no MFA")

        record("R7", account,
               "Password unchanged since departure")

    # R2: Sign-in after departure
    for i in range(signin_count):
        account = accounts[i]

        account["last_sign_in"] = (
            REFERENCE_DATE - timedelta(days=1)
        )

        record("R2", account,
               "Sign-in recorded after departure")

    # R3: Retained privileged access
    for i in range(privileged_count):
        account = accounts[i]

        access.append({
            "upn": account["upn"],
            "group_or_role": "Global Administrator",
            "is_privileged": "yes"
        })

        record("R3", account,
               "Departed user retains administrator role")

    # R4: Disabled account with leftover license
    account = accounts[lingering_count]
    account["license"] = "Microsoft 365"

    record("R4", account,
           "Disabled account retains paid license")

    # R5: Orphaned account
    orphan = {
        "upn": f"orphan@{org_name}.example",
        "person_id": "",
        "email": f"orphan@{org_name}.example",
        "system": "Entra ID",
        "enabled": "yes",
        "created": REFERENCE_DATE - timedelta(days=200),
        "last_sign_in": REFERENCE_DATE - timedelta(days=2),
        "password_last_set": REFERENCE_DATE - timedelta(days=100),
        "mfa_registered": "no",
        "license": "Microsoft 365",
        "is_service_account": "no"
    }

    accounts.append(orphan)

    record("R5", orphan,
           "Account has no matching roster identity")

    # R8: Inactive contractor with no end date
    person = roster[-1]
    account = accounts[len(roster) - 1]

    person["person_type"] = "contractor"
    person["end_date"] = None

    account["last_sign_in"] = (
        REFERENCE_DATE - timedelta(days=120)
    )

    record("R8", account,
           "Inactive contractor has no end date")

def generate_organization(org_name, size, departed_count):
    roster = []
    terminations = []
    accounts = []
    access = []

    departments = [
        "IT",
        "Finance",
        "Operations",
        "Human Resources",
        "Administration"
    ]

    for i in range(1, size + 1):
        person_id = f"{org_name.upper()}-{i:03d}"
        name = fake.name()
        email = f"user{i:03d}@{org_name}.example"

        person_type = random.choice([
            "employee",
            "contractor",
            "intern",
            "volunteer"
        ])

        department = random.choice(departments)

        start_date = REFERENCE_DATE - timedelta(
            days=random.randint(365, 1500)
        )

        departed = i <= departed_count

        end_date = (
            REFERENCE_DATE - timedelta(
                days=random.randint(10, 180)
            )
            if departed else None
        )

        status = "departed" if departed else "active"

        roster.append({
            "person_id": person_id,
            "name": name,
            "email": email,
            "person_type": person_type,
            "department": department,
            "start_date": start_date,
            "end_date": end_date,
            "status": status
        })

        if departed:
            terminations.append({
                "person_id": person_id,
                "end_date": end_date,
                "offboarding_ticket_closed": "yes"
            })

        last_sign_in = (
            end_date - timedelta(days=1)
            if departed else
            REFERENCE_DATE - timedelta(days=1)
        )

        accounts.append({
            "upn": email,
            "person_id": person_id,
            "email": email,
            "system": "Entra ID",
            "enabled": "no" if departed else "yes",
            "created": start_date,
            "last_sign_in": last_sign_in,
            "password_last_set": last_sign_in,
            "mfa_registered": "yes",
            "license": "" if departed else "Microsoft 365",
            "is_service_account": "no"
        })

        if not departed:
            access.append({
                "upn": email,
                "group_or_role": f"{department} Users",
                "is_privileged": "no"
            })

    plant_weaknesses(
        org_name,
        roster,
        terminations,
        accounts,
        access
    )
    
    datasets = {
        "roster": roster,
        "terminations": terminations,
        "accounts": accounts,
        "access": access
    }

    org_dir = SYNTHETIC_DIR / org_name
    org_dir.mkdir(parents=True, exist_ok=True)

    for filename, records in datasets.items():
        df = pd.DataFrame(
            records,
            columns=SCHEMAS[filename]
        )

        df.to_csv(
            org_dir / f"{filename}.csv",
            index=False
        )

    print(f"Generated {org_name}: {size} people") 


if __name__ == "__main__":
    create_templates()

    generate_organization("nonprofit", 25, 5)
    generate_organization("tutoring", 40, 10)
    generate_organization("clinic", 60, 15)

    pd.DataFrame(ANSWER_KEY).to_csv(
        SYNTHETIC_DIR / "answer_key.csv",
        index=False
    )

    print(f"Total planted findings: {len(ANSWER_KEY)}")
    print("Answer key created successfully.")