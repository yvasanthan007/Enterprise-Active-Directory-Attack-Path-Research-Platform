# Day 5 – Active Directory Permissions and Privilege Relationships

## Objective

Understand Active Directory permissions and implement permission relationship analysis in the enterprise directory model.

## Concepts Learned

- Authentication and authorization
- Access Control Lists (ACL)
- Access Control Entries (ACE)
- GenericAll
- GenericWrite
- WriteMembers
- WriteDACL
- WriteOwner
- Read permissions

## Implementation

- Extended the synthetic directory JSON with permission relationships.
- Implemented permission parsing using Python.
- Implemented privileged permission detection.
- Implemented permission principal and target validation.

## Validation Results

| Test | Result |
|---|---|
| Valid permission references | Passed |
| Unknown permission target detection | Passed |
| Privileged permission detection | Passed |
| Ordinary read permission exclusion | Passed |

## Security Relevance

Permission relationships are essential to understanding access control and identifying potential privilege escalation paths in Active Directory environments.

Privileged permissions are flagged for further review. Their presence alone does not confirm a vulnerability.

## Current Limitations

- Permissions are simulated rather than collected from a live Active Directory environment.
- Privileged permissions are classified using predefined rules.
- Invalid permission relationships are reported but still displayed and counted.

## Status

Day 5 implementation and validation completed successfully.