# Active Directory Permission Analysis

## Objective

Analyze modeled Active Directory permissions and identify potentially high-impact access rights.

## Permissions Analyzed

| Principal | Target | Permission | Classification |
|---|---|---|---|
| admin01 | IT_Admins | GenericAll | High Impact |
| admin01 | HR_Staff | WriteMembers | High Impact |
| employee01 | HR-PC-01 | Read | Standard |
| employee02 | Finance_Staff | Read | Standard |

## Analysis Summary

- Total permissions: 4
- Potentially high-impact permissions: 2
- Standard permissions: 2

## High-Impact Permissions

- GenericAll: Broad control over the target object.
- WriteMembers: Ability to modify group membership.

## Implementation

The permission analyzer loads permission records from `lab/enterprise-directory.json`, classifies them using predefined rules, and displays the analysis results.

## Limitation

This implementation analyzes simulated permission records. Live Active Directory security descriptor and effective-access analysis are future enhancements.

## Conclusion

Permission classification provides an initial foundation for identifying potentially risky access relationships in enterprise Active Directory environments.