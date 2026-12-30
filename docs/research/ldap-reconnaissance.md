# Day 7: LDAP Reconnaissance

## Objective

Collect detailed Active Directory identity attributes
and relationships using LDAP3.

## Features Implemented

- User attribute enumeration
- Distinguished Name retrieval
- Department enumeration
- Group membership enumeration
- MemberOf relationship extraction
- JSON relationship export

## Results

- Users enumerated: 3
- Groups enumerated: 3
- Membership relationships extracted: 3

## Key Learning

LDAP search filters distinguish human user objects
from computer objects.

Group membership relationships can be represented
as directed graph edges.

## Future Improvements

- Nested group enumeration
- Organizational Unit relationships
- Permission relationship extraction
- Identity graph construction