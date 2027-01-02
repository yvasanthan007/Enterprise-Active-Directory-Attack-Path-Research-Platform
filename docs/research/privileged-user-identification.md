# Privileged User Identification

## Objective

Identify users who belong to predefined privileged groups in the enterprise Active Directory model.

## Privileged Groups

- IT_Admins
- Domain Admins
- Enterprise Admins
- Schema Admins

## Implementation

The analyzer loads users and groups from `lab/enterprise-directory.json`, checks group membership, and identifies users belonging to privileged groups.

## Results

| Metric | Count |
|---|---:|
| Total Users | 3 |
| Privileged Users | 1 |
| Standard Users | 2 |

## Identified Privileged User

- Username: admin01
- Group: IT_Admins
- Classification: PRIVILEGED

## Limitation

The current implementation checks direct group membership only. Nested group membership and actual Active Directory effective permissions are future enhancements.

## Conclusion

Privileged user identification provides an important foundation for understanding elevated access and potential attack paths within enterprise Active Directory environments.