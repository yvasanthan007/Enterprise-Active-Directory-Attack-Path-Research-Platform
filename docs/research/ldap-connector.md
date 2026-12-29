# LDAP Connector Research

## Objective

Develop a Python-based LDAP connector capable of
retrieving Active Directory objects.

## Technologies

- Python 3.12
- LDAP3 2.9.1
- Mock Active Directory
- JSON

## Implementation

The connector loads enterprise directory data from
a JSON file and creates a simulated LDAP directory.

## LDAP Operations

- Bind authentication
- User enumeration
- Group enumeration
- Computer enumeration
- LDAP search filters

## Results

| Object | Count |
|--------|-------|
| Users | 3 |
| Groups | 3 |
| Computers | 3 |

## Key Learning

Active Directory computer objects inherit from
the user object class. Therefore, additional LDAP
filters are required to distinguish human users
from computers.

## Future Work

- Group membership enumeration
- Organizational Unit enumeration
- Live LDAP connection to an authorized AD lab
- Identity graph integration