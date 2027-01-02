
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DIRECTORY_FILE = BASE_DIR / "lab" / "enterprise-directory.json"

PRIVILEGED_GROUPS = {
    "IT_Admins",
    "Domain Admins",
    "Enterprise Admins",
    "Schema Admins"
}


def load_directory():
    with open(DIRECTORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def identify_privileged_users(directory):
    users = directory.get("users", [])
    groups = directory.get("groups", [])

    privileged_users = []

    group_memberships = {}

    for group in groups:
        group_name = group["name"]
        members = group.get("members", [])

        group_memberships[group_name] = members

    print("\nPrivileged User Identification")
    print("=" * 45)

    for user in users:
        username = user["username"]

        for group_name, members in group_memberships.items():
            if username in members and group_name in PRIVILEGED_GROUPS:
                privileged_users.append({
                    "username": username,
                    "group": group_name
                })

                print(f"Username: {username}")
                print(f"Privileged Group: {group_name}")
                print("Classification: PRIVILEGED")
                print("-" * 45)

    print("\nPrivileged User Summary")
    print("=" * 45)
    print(f"Total Users: {len(users)}")
    print(f"Privileged Users: {len(privileged_users)}")
    print(f"Standard Users: {len(users) - len(privileged_users)}")

    return privileged_users


def main():
    directory = load_directory()
    identify_privileged_users(directory)


if __name__ == "__main__":
    main()
