# Enterprise-Active-Directory-Attack-Path-Research-Platform

<img width="1254" height="1254" alt="image" src="https://github.com/user-attachments/assets/6aecd89b-6cfd-4b58-9929-a7716e75b00c" />


Research-driven platform for Active Directory reconnaissance, identity relationship analysis, attack-path discovery, and evidence-based risk prioritization.

## Overview

AD Attack-Path Intelligence is a cybersecurity research project focused on analyzing Active Directory environments, identifying identity and permission relationships, discovering potential attack paths, and prioritizing risks using evidence-based analysis.

The platform aims to develop a custom intelligence engine that connects directory reconnaissance, relationship analysis, graph-based reasoning, and attack-path evaluation.

## Objectives

- Build a custom Active Directory reconnaissance engine.
- Analyze users, groups, computers, permissions, and relationships.
- Construct an evidence-aware identity relationship graph.
- Discover and prioritize potential attack paths.
- Evaluate path prerequisites and validation status.
- Generate understandable research reports.
- Explore local AI-assisted explanations using collected evidence.

## Technology Stack

- Python
- LDAP3
- NetworkX
- FastAPI
- React and TypeScript
- React Flow
- Ollama
- Pytest

## Research Scope

The project will be developed and tested in an isolated, authorized Active Directory lab. Its focus is attack-path research and analysis, not uncontrolled exploitation.

## Development Status

**Status:** Planning and foundation stage


# Development Roadmap

<img width="1480" height="2326" alt="image" src="https://github.com/user-attachments/assets/88dbcdb0-7146-4768-b028-35f9717de0b2" />


## Milestone 1 — Active Directory Foundations
**Days 1–6**

- Study enterprise AD architecture.
- Understand domains, forests, OUs and domain controllers.
- Learn DNS, LDAP, Kerberos and NTLM.
- Study users, groups, ACLs and permissions.
- Design and configure an isolated AD lab.

**Completion:** Working lab and architecture documentation.

## Milestone 2 — AD Reconnaissance Engine
**Days 7–12**

- Learn LDAP and directory queries.
- Study Python LDAP3.
- Enumerate users, groups and computers.
- Collect group memberships and relevant attributes.
- Normalize and export directory data as JSON.

**Completion:** Custom Python reconnaissance engine.

## Milestone 3 — Identity Relationship Graph
**Days 13–18**

- Study nested groups and access control.
- Learn graph theory.
- Implement graph construction using NetworkX.
- Represent identities, permissions and assets.
- Preserve evidence for every relationship.

**Completion:** Evidence-aware AD relationship graph.

## Milestone 4 — Attack-Path Intelligence
**Days 19–24**

- Implement BFS and DFS.
- Discover potential paths to sensitive assets.
- Model path prerequisites.
- Develop risk scoring and prioritization.
- Produce evidence-linked path reports.

**Completion:** Custom attack-path analysis engine.

## Milestone 5 — Platform Development
**Days 25–28**

- Build FastAPI endpoints.
- Develop the React interface.
- Visualize graphs using React Flow.
- Integrate a local LLM through Ollama.
- Generate evidence-grounded explanations.

**Completion:** Interactive platform prototype.

## Milestone 6 — Evaluation and Documentation
**Days 29–30**

- Test against controlled lab scenarios.
- Evaluate path accuracy and false positives.
- Evaluate risk prioritization.
- Test AI explanation factuality.
- Document limitations and research findings.
- Prepare a demonstration.

**Completion:** MVP demonstration and research report.

## Development Principles

1. Learn concepts before implementing them.
2. Build custom components instead of blindly wrapping existing tools.
3. Every relationship must have supporting evidence.
4. A graph path is not automatically an exploitable path.
5. Keep testing inside authorized lab environments.
6. Record decisions, limitations and test results.

