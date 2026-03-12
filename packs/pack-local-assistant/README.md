# Pack: Local-First Assistants

## Purpose

The Local-First Assistant pack extends ProjectOS for systems that operate primarily on a user's local machine, interacting with files, browsers, messages, emails, system APIs, and personal data. It addresses the trust and safety challenges unique to software that has deep access to a user's personal computing environment, where the boundary between helpful automation and dangerous overreach is defined by precise permission controls and context awareness.

## What This Pack Adds

- **Local permissions model** — A granular permission framework for controlling what the assistant can read, write, execute, and observe on the local system, with explicit opt-in requirements for sensitive capabilities.
- **File, browser, message, and email gating** — Separate approval gates for each major interaction surface (filesystem, web browser, messaging apps, email clients), preventing capability creep across domains.
- **Sensitive context protection** — Rules for identifying, isolating, and protecting sensitive information encountered during local operations, including credentials, personal communications, financial data, and health records.
- **Prompt injection resistance for local context** — Defenses against prompt injection attacks that exploit locally available content (documents, emails, web pages, clipboard data) to manipulate assistant behavior.
- **Operator sovereignty enforcement** — Hard constraints ensuring the human operator retains final authority over all actions, with no autonomous execution of irreversible operations.

## Risk Emphasis

| Risk Area | Concern |
|---|---|
| Permission overreach | Assistants accumulating broad permissions over time through convenience-driven approvals, creating a large attack surface. |
| Cross-domain leakage | Information from one domain (e.g., private emails) leaking into another domain (e.g., browser-based actions) through shared assistant context. |
| Local prompt injection | Malicious content in local files, emails, or web pages hijacking assistant behavior to exfiltrate data or execute unauthorized actions. |
| Sensitive data exposure | Personal credentials, financial information, or private communications being logged, transmitted, or included in AI model context without adequate protection. |
| Autonomy violation | The assistant taking irreversible actions (deleting files, sending messages, making purchases) without explicit human confirmation. |
| Context persistence | Sensitive information persisting in assistant memory or logs beyond its intended use, creating a long-term privacy risk. |

## Layers and Docs Most Affected

- **Security layer** — Permission model, data classification, credential protection, prompt injection defenses.
- **Control layer** — Approval gates per interaction surface, operator sovereignty constraints, irreversibility checks.
- **Truth layer** — Permission audit records, action logs, context retention policies.
- **Intelligence layer** — Agent boundary definitions for local assistants, skill permission requirements.
- **Documentation layer** — Permission model documentation, user-facing safety explanations, incident response for local breaches.

## Extending the Core

This pack does not fork or replace any core ProjectOS structure. It extends the singular core by:

1. Adding local-assistant-specific truth record templates for permission audits, action logs, and context retention compliance.
2. Introducing per-surface approval gates (file, browser, message, email) that integrate with the core control layer's gating mechanisms.
3. Providing local prompt injection defense rules that extend the core security layer's threat model.
4. Defining domain-specific failure modes for local assistants (permission creep, context leakage, autonomy violation) that integrate with the standard failure mode vocabulary.
5. Contributing operator sovereignty constraints as a first-class concept in the control layer.

All extensions are additive. Removing this pack returns the project to the base ProjectOS operating model with no structural damage.
