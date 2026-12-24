
# Day 1 - Enterprise Active Directory Architecture

"Great systems aren't built in a single sprint—they are forged one working module, one fixed bug, and one clean commit at a time."

## 1. Project Lab Environment

Organization: ABC Technologies

Domain: abc.local

Domain Controller: DC01

Operating System: Windows Server

## 2. Main Components

- Domain Controller: Central directory and authentication server.
- Domain: Logical administrative boundary.
- Users: Employee identities.
- Groups: Collections of directory accounts.
- Computers: Domain-joined workstations and servers.
- Organizational Units: Containers used to organize directory objects.

## 3. Architecture Diagram

```mermaid
flowchart TD
    A["ABC Technologies"] --> B["Active Directory Domain: abc.local"]

    B --> C["Domain Controller: DC01"]

    C --> D["IT Department"]
    C --> E["HR Department"]
    C --> F["Finance Department"]

    D --> G["IT Users"]
    D --> H["IT Computers"]

    E --> I["HR Users"]
    E --> J["HR Computers"]

    F --> K["Finance Users"]
    F --> L["Finance Computers"]
```

## 4. Why Active Directory?

Active Directory centrally manages enterprise identities,
computers, groups and access permissions.

## 5. Relevance to Our Research

Our platform will study how identities, groups,
permissions and computer relationships can create
potential security exposure.

## 6. Day 1 Learning Outcome

- Understood enterprise Active Directory architecture.
- Identified major directory components.
- Designed a fictional enterprise environment.
- Created the initial architecture diagram.
