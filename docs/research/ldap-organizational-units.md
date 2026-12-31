# LDAP Organizational Unit Enumeration

## Objective

Enumerate Organizational Units from Active Directory and identify
the directory objects contained within them.

## LDAP Search Filter

(objectClass=organizationalUnit)

## LDAP Search Scope

SUBTREE is used to discover Organizational Units throughout
the directory.

LEVEL is used to identify objects directly contained within
each Organizational Unit.

## Relationship Extraction

The LDAP connector extracts containment relationships between
users, computers, and their parent Organizational Units.

## Results

- Organizational Units: 5
- Containment relationships: 6
- Group membership relationships: 3
- Total relationships: 9

## Output

output/ldap_relationships.json

## Conclusion

Organizational Unit enumeration provides structural context
for enterprise identity graph construction.