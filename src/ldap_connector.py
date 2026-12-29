import json
from pathlib import Path

from ldap3 import (
    Server,
    Connection,
    MOCK_SYNC,
    OFFLINE_AD_2012_R2,
    SUBTREE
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
            "sn": username
        }

        if username == "admin01":
            attributes["userPassword"] = "LabPassword123"

        connection.strategy.add_entry(
            f"CN={escape_rdn(username)},OU={escape_rdn(department)},{base_dn}",
            attributes
        )

    for group in data["groups"]:
        connection.strategy.add_entry(
            f"CN={escape_rdn(group['name'])},{base_dn}",
            {
                "objectClass": ["top", "group"],
                "cn": group["name"]
            }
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
    else:
        print("LDAP connection failed")
        print(connection.result)

    connection.unbind()


if __name__ == "__main__":
    main()