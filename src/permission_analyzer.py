import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DIRECTORY_FILE = BASE_DIR / "lab" / "enterprise-directory.json"

PRIVILEGED_PERMISSIONS = {
    "GenericAll",
    "GenericWrite",
    "WriteMembers",
    "WriteDACL",
    "WriteOwner"
}


def load_directory():
    with open(DIRECTORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def analyze_permissions(directory):
    permissions = directory.get("permissions", [])

    privileged_entries = []

    print("\nActive Directory Permission Analysis")
    print("=" * 45)

    for entry in permissions:
        principal = entry["principal"]
        target = entry["target"]
        permission = entry["permission"]

        status = (
            "HIGH IMPACT"
            if permission in PRIVILEGED_PERMISSIONS
            else "STANDARD"
        )

        print(f"Principal: {principal}")
        print(f"Target: {target}")
        print(f"Permission: {permission}")
        print(f"Risk Classification: {status}")
        print("-" * 45)

        if status == "HIGH IMPACT":
            privileged_entries.append(entry)

    print("\nPermission Analysis Summary")
    print("=" * 45)
    print(f"Total Permissions: {len(permissions)}")
    print(f"Potentially High-Impact Permissions: {len(privileged_entries)}")
    print(f"Standard Permissions: {len(permissions) - len(privileged_entries)}")

    return privileged_entries


def main():
    directory = load_directory()
    analyze_permissions(directory)


if __name__ == "__main__":
    main()