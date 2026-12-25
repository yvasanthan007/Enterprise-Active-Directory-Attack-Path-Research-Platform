import json

with open("lab/enterprise-directory.json", "r") as file:
    directory = json.load(file)

print("Organization:", directory["organization"])
print("Domain:", directory["domain"])

print("\nOrganizational Units:")

for ou in directory["organizational_units"]:
    print("-", ou)

print("\nDirectory Users:")

for user in directory["users"]:
    print(user["username"], "|", user["department"], "|", user["group"])
