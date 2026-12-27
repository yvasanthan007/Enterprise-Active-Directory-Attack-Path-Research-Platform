# Day 4 – Active Directory Objects and Identity Relationships

## Objective
Model Active Directory objects and understand relationships between users, groups, computers, and Organizational Units.

## Implementation
- Extended the synthetic enterprise directory JSON.
- Added security groups and group membership.
- Added workstation and domain controller computer objects.
- Updated the Python directory reader.
- Implemented identity relationship validation.

## Validation Tests

| Test | Result |
|---|---|
| Valid group membership | Passed |
| Unknown group member detection | Passed |
| Computer OU validation | Passed |
| User group reference validation | Passed |

## Security Relevance
Identity relationships are fundamental to understanding enterprise access structures. This model will support future privilege analysis and potential attack-path identification.

## Status
Day 4 implementation completed successfully.