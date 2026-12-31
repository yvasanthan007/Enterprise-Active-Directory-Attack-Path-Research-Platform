import json
from pathlib import Path

from ldap3 import (
    Server,
    Connection,
    MOCK_SYNC,
    OFFLINE_AD_2012_R2,
    SUBTREE,
    LEVEL
)
from ldap3.utils.dn import escape_rdn


def load_directory():
    path = Path(__file__).resolve().parent.parent / "lab" / "enterprise-directory.json"

    with open(path, encoding="utf-8") as file:
        return json.load(file)


def create_mock_directory(data):
    base_dn = ",".join(
        f"DC={part}" for part in data["domain"].split(".")
    )

    server = Server(
        "mock-dc01.abc.local",
        get_info=OFFLINE_AD_2012_R2
    )

    connection = Connection(
        server,
        user=f"CN=admin01,OU=IT,{base_dn}",
        password="LabPassword123",
        client_strategy=MOCK_SYNC
    )

    connection.strategy.add_entry(
        base_dn,
        {
            "objectClass": ["top", "domain"],
            "dc": data["domain"].split(".")[0]
        }
    )

    for ou in data["organizational_units"]:
        connection.strategy.add_entry(
            f"OU={escape_rdn(ou)},{base_dn}",
            {
                "objectClass": ["top", "organizationalUnit"],
                "ou": ou
            }
        )

    for user in data["users"]:
        username = user["username"]
        department = user["department"]

        attributes = {
            "objectClass": ["top", "person"],
            "cn": username,
            "sn": username,
            "sAMAccountName": username,
            "department": department
        }

        if username == "admin01":
            attributes["userPassword"] = "LabPassword123"

        connection.strategy.add_entry(
            f"CN={escape_rdn(username)},OU={escape_rdn(department)},{base_dn}",
            attributes
        )

        user_dns = {
        user["username"]: (
            f"CN={escape_rdn(user['username'])},"
            f"OU={escape_rdn(user['department'])},{base_dn}"
        )
        for user in data["users"]
    }

    for group in data["groups"]:
        member_dns = [
            user_dns[member]
            for member in group["members"]
        ]

        attributes = {
            "objectClass": ["top", "group"],
            "cn": group["name"]
        }

        if member_dns:
            attributes["member"] = member_dns

        connection.strategy.add_entry(
            f"CN={escape_rdn(group['name'])},{base_dn}",
            attributes
        )

    for computer in data["computers"]:
        connection.strategy.add_entry(
            f"CN={escape_rdn(computer['name'])},OU={escape_rdn(computer['ou'])},{base_dn}",
            {
                "objectClass": ["top", "computer"],
                "cn": computer["name"]
            }
        )

    return connection, base_dn


def search_objects(
    connection,
    base_dn,
    object_class,
    label,
    exclude_computers=False
):
    search_filter = f"(objectClass={object_class})"

    if exclude_computers:
        search_filter = "(&(objectClass=person)(!(objectClass=computer)))"

    connection.search(
        search_base=base_dn,
        search_filter=search_filter,
        search_scope=SUBTREE,
        attributes=["cn"]
    )

    names = sorted(str(entry.cn) for entry in connection.entries)

    print(f"\nLDAP {label}:")

    for name in names:
        print("-", name)

    print(f"Total {label}: {len(names)}")

def enumerate_users(connection, base_dn):
    search_filter = "(&(objectClass=person)(!(objectClass=computer)))"

    connection.search(
        search_base=base_dn,
        search_filter=search_filter,
        search_scope=SUBTREE,
        attributes=[
            "cn",
            "sAMAccountName",
            "department"
        ]
    )

    print("\nDetailed User Information:")

    for entry in sorted(connection.entries, key=lambda entry: str(entry.cn)):
        print("Username:", entry.sAMAccountName)
        print("Department:", entry.department)
        print("Distinguished Name:", entry.entry_dn)
        print("-" * 50)

def enumerate_group_memberships(connection, base_dn):
    connection.search(
        search_base=base_dn,
        search_filter="(objectClass=group)",
        search_scope=SUBTREE,
        attributes=["cn", "member"]
    )

    print("\nLDAP Group Memberships:")

    for entry in sorted(connection.entries, key=lambda entry: str(entry.cn)):
        print("Group:", entry.cn)

        members = sorted(str(member) for member in entry.member)

        if members:
            for member in members:
                print("Member:", member)
        else:
            print("Member: None")

        print("-" * 50)

def extract_group_relationships(connection, base_dn):
    connection.search(
        search_base=base_dn,
        search_filter="(objectClass=group)",
        search_scope=SUBTREE,
        attributes=["cn", "member"]
    )

    relationships = []

    for entry in connection.entries:
        for member in entry.member:
            relationships.append({
                "source": str(member),
                "relationship": "MemberOf",
                "target": entry.entry_dn
            })

    return sorted(
        relationships,
        key=lambda item: (item["source"], item["target"])
    )

def export_relationships(relationships):
    output_dir = Path(__file__).resolve().parent.parent / "output"
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "ldap_relationships.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(relationships, file, indent=4)

    print("\nRelationships exported to:")
    print(output_file)

def enumerate_organizational_units(connection, base_dn):
    connection.search(
        search_base=base_dn,
        search_filter="(objectClass=organizationalUnit)",
        search_scope=SUBTREE,
        attributes=["ou"]
    )

    print("\nLDAP Organizational Units:")

    entries = sorted(
        connection.entries,
        key=lambda entry: str(entry.ou)
    )

    for entry in entries:
        print("OU Name:", entry.ou)
        print("Distinguished Name:", entry.entry_dn)
        print("-" * 50)

    print(f"Total Organizational Units: {len(entries)}")

def extract_ou_relationships(connection, base_dn):
    connection.search(
        search_base=base_dn,
        search_filter="(objectClass=organizationalUnit)",
        search_scope=SUBTREE,
        attributes=["ou"]
    )

    ou_dns = [entry.entry_dn for entry in connection.entries]
    relationships = []

    object_filter = (
        "(&(|(objectClass=person)(objectClass=computer))"
        "(!(objectClass=group)))"
    )

    for ou_dn in ou_dns:
        connection.search(
            search_base=ou_dn,
            search_filter=object_filter,
            search_scope=LEVEL,
            attributes=["cn"]
        )

        for entry in connection.entries:
            relationships.append({
                "source": entry.entry_dn,
                "relationship": "ContainedIn",
                "target": ou_dn
            })

    return sorted(
        relationships,
        key=lambda item: (item["source"], item["target"])
    )

def main():
    data = load_directory()
    connection, base_dn = create_mock_directory(data)

    if connection.bind():
        print("LDAP connection successful")
        print("Server:", connection.server.host)
        print("Domain:", data["domain"])
        print("Mode: Mock Active Directory")

        search_objects(connection, base_dn, "person", "Users", exclude_computers=True)
        search_objects(connection, base_dn, "group", "Groups")
        search_objects(connection, base_dn, "computer", "Computers")
        enumerate_users(connection, base_dn)
        enumerate_group_memberships(connection, base_dn)
        enumerate_organizational_units(connection, base_dn)

        membership_relationships = extract_group_relationships(
            connection, base_dn
        )

        ou_relationships = extract_ou_relationships(
        connection, base_dn
        )

        relationships = membership_relationships + ou_relationships

        export_relationships(relationships)

        print("Membership relationships:", len(membership_relationships))
        print("OU containment relationships:", len(ou_relationships))
        print("Total relationships:", len(relationships))
    else:
        print("LDAP connection failed")
        print(connection.result)

    connection.unbind()


if __name__ == "__main__":
    main()