import json
from pathlib import Path

# Load directory data
project_root = Path(__file__).resolve().parent.parent
json_path = project_root / "lab" / "enterprise-directory.json"

with open(json_path, "r") as file:
    directory = json.load(file)

# Organization details
print("Organization:", directory["organization"])
print("Domain:", directory["domain"])
print("Forest:", directory["forest"])
print("Domain Controller:", directory["domain_controller"])

# Organizational Units
print("\nOrganizational Units:")

for ou in directory["organizational_units"]:
    print("-", ou)

# Directory Users
print("\nDirectory Users:")

for user in directory["users"]:
    print(
        user["username"],
        "|",
        user["department"],
        "|",
        user["group"]
    )

# Security Groups
print("\nSecurity Groups:")

for group in directory["groups"]:
    print("\nGroup:", group["name"])

    for member in group["members"]:
        print("  Member:", member)

# Computers
# Computers
print("\nDirectory Computers:")

for computer in directory["computers"]:
    print(
        computer["name"],
        "|",
        computer.get("operating_system", "Not specified"),
        "|",
        computer.get("role", "Workstation"),
        "|",
        "OU:", computer["ou"]
    )

# Identity Relationship Validation

print("\nIdentity Relationship Validation:")

# Collect existing directory objects
existing_users = {
    user["username"] for user in directory["users"]
}

existing_groups = {
    group["name"] for group in directory["groups"]
}

existing_ous = set(directory["organizational_units"])

issues = []

# Validate user group references
for user in directory["users"]:
    if user["group"] not in existing_groups:
        issues.append(
            f"User {user['username']} references unknown group {user['group']}"
        )

# Validate group members
for group in directory["groups"]:
    for member in group["members"]:
        if member not in existing_users:
            issues.append(
                f"Group {group['name']} contains unknown user {member}"
            )

# Validate computer OU references
for computer in directory["computers"]:
    if computer["ou"] not in existing_ous:
        issues.append(
            f"Computer {computer['name']} references unknown OU {computer['ou']}"
        )

# Display validation results
if issues:
    print("\nIssues Found:")

    for issue in issues:
        print("-", issue)
else:
    print("All identity relationships are valid.")