# Active Directory Attack-Path Intelligence — Development Roadmap

**Project Start:** 19 December 2026  
**Target MVP Completion:** 17 January 2027  
**Duration:** 30 Days  
**Daily Commitment:** 2–3 Hours

## Project Goal

Develop a research-focused Active Directory attack-path intelligence platform that performs directory reconnaissance, identity relationship analysis, graph-based attack-path discovery, evidence-based risk prioritization, and AI-assisted explanations.

## Milestone 1 — Active Directory Foundations
**19–24 December 2026**

- Day 1: Enterprise network and AD architecture.
- Day 2: Domains, forests, OUs, users and groups.
- Day 3: DNS, LDAP, Kerberos and NTLM.
- Day 4: AD permissions, ACLs and delegation.
- Day 5: Windows Server and AD DS setup.
- Day 6: Configure users, groups and client machines.

**Deliverable:** Isolated AD lab and architecture documentation.

## Milestone 2 — AD Reconnaissance Engine
**25–30 December 2026**

- Day 7: LDAP fundamentals.
- Day 8: Distinguished Names and LDAP filters.
- Day 9: Python LDAP3.
- Day 10: User and group enumeration.
- Day 11: Computer and membership enumeration.
- Day 12: JSON export and data normalization.

**Deliverable:** Custom Python reconnaissance engine.

## Milestone 3 — Identity Relationship Graph
**31 December 2026 – 5 January 2027**

- Day 13: Nested groups and identity relationships.
- Day 14: ACLs and access permissions.
- Day 15: Privileged accounts and delegation.
- Day 16: Graph theory.
- Day 17: NetworkX.
- Day 18: AD relationship graph implementation.

**Deliverable:** Evidence-aware identity relationship graph.

## Milestone 4 — Attack-Path Intelligence
**6–11 January 2027**

- Day 19: BFS and DFS.
- Day 20: Shortest-path algorithms.
- Day 21: Path prerequisites and validation.
- Day 22: Privilege and asset criticality.
- Day 23: Risk-scoring algorithm.
- Day 24: Evidence-based path reporting.

**Deliverable:** Custom attack-path intelligence engine.

## Milestone 5 — Platform Development
**12–15 January 2027**

- Day 25: FastAPI backend.
- Day 26: React frontend.
- Day 27: Interactive graph visualization.
- Day 28: Ollama integration.

**Deliverable:** Interactive platform prototype.

## Milestone 6 — Testing and Finalization
**16–17 January 2027**

- Day 29: Testing, evaluation and bug fixing.
- Day 30: Documentation, demonstration and release.

**Deliverable:** MVP and research report.

## Development Workflow

For every development task:

1. Learn the underlying concepts.
2. Perform a practical experiment.
3. Implement the feature.
4. Test and debug.
5. Record evidence and documentation.
6. Commit completed work to GitHub.

## Research and Validation Principles

- Develop and test only in authorized environments.
- Every discovered relationship must have supporting evidence.
- A graph connection must not automatically be considered exploitable.
- Record prerequisites and validation status for potential attack paths.
- AI-generated explanations must be grounded in collected evidence.
- Evaluate false positives, false negatives and limitations.

## Final Goal

**17 January 2027 — Complete the first demonstrable MVP.**