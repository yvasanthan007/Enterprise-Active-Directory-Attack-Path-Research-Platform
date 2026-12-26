domain = "abc.local"
username = "employee01"
department = "HR"

base_dn = ",".join(
    f"DC={part}" for part in domain.split(".")
)

user_dn = f"CN={username},OU={department},{base_dn}"

print("Domain:", domain)
print("Base DN:", base_dn)
print("User DN:", user_dn)