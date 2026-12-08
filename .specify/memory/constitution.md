<!--
Sync Impact Report:
- Version change: 1.2.1 -> 1.2.2 (editorial self-compliance polish)
- Modified principles:
  - III: Replaced lowercase `must` in Rationale with `need to` for strict BCP
    14 keyword hygiene.
- Modified sections:
  - Development Workflow & Quality Gates: Clarified `applicable sequential
    gates` so phase-specific gates (such as Adversarial Clarification Gate)
    apply in their respective workflow phase without ambiguity.
- Added sections: None
- Removed sections: None
- Follow-up TODOs: None
-->
# 22_git (Git & GitHub Version Control Training) Constitution

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD",
"SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be
interpreted as described in BCP 14 (RFC 2119, RFC 8174) when, and only when,
they appear in all capitals, as shown here.

## Core Principles

### I. Target Audience & Pedagogical Clarity

This project creates and verifies vocational training curriculum materials
(`docs/*.md`) and hands-on lab code across three progressive units—Unit 1
(Local Git Basics), Unit 2 (GitHub Remote & Basic Branch/PR Collaboration), and
Unit 3 (Branching Strategies)—for job seekers (high school graduates or higher,
non-computer-science majors).

- All curriculum materials and labs MUST follow a gradual, step-by-step
  difficulty progression.
- Materials MUST NOT assume prior computer science theory knowledge.
- Unavoidable technical terms MUST be explained inline in plain language within
  Korean comments in learner code or in the curriculum prose.

**Rationale**: Learners entering vocational training without a CS background
need clear scaffolding and immediate vocabulary support so conceptual gaps do
not block hands-on practice.

### II. Evidence-Based Decisions (NON-NEGOTIABLE)

- All technical, architectural, and pedagogical decisions—including
  clarification critiques, risk assessments, and proposed options—MUST be
  grounded in verifiable evidence obtained through research tools prior to
  execution (official references, official guides, reference implementations,
  and verified industry trends).
- Agents MUST NOT make guesses, rely solely on memory, or make unverified
  unilateral decisions.

**Rationale**: Unverified assumptions introduce outdated commands, inaccurate
Git/GitHub workflows, and misleading instruction into beginner training
materials.

### III. Authentic Implementation (NON-NEGOTIABLE)

- Lab code MUST demonstrate real working functionality using the intended
  libraries, APIs, commands, and data flows.
- Lab code MUST NOT use mock implementations, hardcoded outputs, or bypass
  logic solely to pass tests.
- Deterministic tests SHOULD use real local inputs and small real fixtures
  (such as local sample files or small real datasets) instead of fake or stub
  implementations. For Git and remote GitHub workflow labs, deterministic
  tests SHOULD execute real `git` CLI commands inside isolated temporary
  directories with isolated `GIT_CONFIG_GLOBAL` and real local bare
  repositories (`git init --bare`) rather than mocking CLI output or mutating
  host configuration.
- **Recorded Real-Response Exception**: For external API integration tests
  where responses do not change over short periods or where paid API cost or
  stability management is required, the initial real API call response MAY be
  recorded, scrubbed of secrets, tokens, and personally identifiable
  information (PII), and replayed. However, the lab code itself MUST NOT be
  modified or hardcoded for replay, and recorded fixtures SHOULD be refreshed
  periodically when schemas change.

**Rationale**: Learners need to observe authentic tool behavior and failure
modes rather than artificial stubs that break when applied outside the
classroom.

### IV. Pragmatic Test-Driven Development

Verification MUST match the pedagogical complexity of the lab code:

- **Short Procedural Scripts**: Single-file sequential scripts written without
  function/class abstractions, branching pipelines, or multi-module
  orchestration to control beginner difficulty MAY be verified through actual
  execution and runtime output inspection.
- **Modular & Multi-Step Lab Code**: Code containing reusable functions or
  classes, branching pipelines, or multi-component integration MUST follow
  Test-Driven Development—writing failing automated tests first (Red) before
  implementing real code that verifies unit, integration, boundary, and error
  paths.
- **Thin Entry Scripts**: When shared helper modules are verified via TDD, thin
  step-by-step entry scripts that invoke them MAY be verified through real
  integration execution.
- **External API/Service Integration Tests**: Integration tests MUST run against
  real configured endpoints (or replayed recorded responses under Principle
  III); in environments lacking credentials, they MAY be separated via test
  markers, without modifying or mocking the lab code.

**Rationale**: Strict TDD on trivial beginner scripts adds unnecessary
boilerplate, whereas modular labs require automated regression protection.

### V. Multilingual & Pedagogical Code Standards

Role-based language separation MUST be strictly enforced across all project
deliverables:

- **User Conversation & Q&A**: Korean (clear and friendly).
- **Git Commit Messages**: Korean (concrete, detailed, and friendly summary of
  changes).
- **Lab & Test Code Syntax and Identifiers**: English (idiomatic naming,
  avoiding cryptic abbreviations).
- **Lab & Test Code Comments**: Korean (concrete and friendly explanations
  understandable by non-CS majors, describing the purpose and key behavior of
  each step).
- **Reasoning, Specifications, Plans, and Technical Documentation (including
  this Constitution)**: English (concise, declarative, BCP 14-compliant prose).
- Domain datasets, sample queries, and learner-facing output examples MAY use
  Korean when appropriate to the lab context.

All learner-facing Markdown (`README.md`, `docs/*.md`) MUST render cleanly in
GitHub Flavored Markdown (GFM / CommonMark):

1. Fenced code blocks (` ``` `) inside lists MUST maintain the list
   continuation indentation on every line or be placed at the top level
   (0-space indentation).
2. Nested emphasis or three or more consecutive asterisks (`*{3,}`) MUST NOT be
   used; only single `**...**` bold markers are permitted.
3. When a closing `**` is immediately preceded by punctuation (`)`, `"`, `'`,
   `` ` ``, `.`, `%`, etc.) and immediately followed by a Korean particle (조사)
   or word character, CommonMark flanking rules break bold rendering; authors
   MUST use `<strong>...</strong>` HTML tags or rephrase the sentence.

**Rationale**: Separating code identifiers (English) from learner explanations
(Korean) builds industry-standard coding habits while keeping explanations
accessible, and strict GFM rules prevent broken rendering on GitHub.

## Development Workflow & Quality Gates

All repository changes MUST pass the applicable sequential gates:

1. **Research Gate**: Secure official documentation and guide evidence before
   design, clarification, or editing.
2. **Adversarial Clarification Gate**: During `/speckit-clarify`, agents MUST
   screen candidate issues for importance and feasibility first; when
   clarification is warranted, agents MUST conduct multi-persona deep analysis
   from an adversarial critic perspective—explicitly examining consistency,
   contradictions, errors, conflicts, coherence, accuracy, suitability, and
   validity alongside pedagogical value, step length, and beginner
   difficulty—grounded in verified research evidence before asking
   clarification questions.
3. **TDD & Verification Gate**: Classify code as short procedural vs. modular,
   then verify via runtime execution output or test-first (Red-Green-Refactor)
   execution (`tests/`).
4. **Pedagogical Review Gate**: Confirm English identifiers, accessible Korean
   comments, inline term explanations, and absence of mocking or hardcoding.
5. **Markdown GFM Gate**: Run automated lint/tests (`tests/test_markdown_gfm.py`)
   before commit or push to confirm zero errors for code fences, `*{3,}`, and
   `punctuation + ** + particle` patterns.
6. **Commit Gate**: Write concrete, detailed, and friendly Korean Git commit
   messages.

## Governance

- **Supremacy**: This constitution supersedes all informal practices in the
  repository.
- **Compliance & Exceptions**: NON-NEGOTIABLE principles (Principles II and III)
  MUST NOT be deviated from outside the explicit exceptions defined in this
  constitution. Any unavoidable exception to other principles MUST be
  documented with rationale in `plan.md` under `Constitution Check` /
  `Complexity Tracking`. All specifications, plans, and pull requests MUST be
  verified for compliance with this constitution.
- **Amendment Procedure**: Amendments MUST be proposed via `/speckit-constitution`
  (or an explicit governance PR), include a Sync Impact Report summarizing
  changes, update `Last Amended` to the current ISO date (`YYYY-MM-DD`), and
  increment `Version` according to the versioning policy below.
- **Versioning Policy**: Versioning follows Semantic Versioning
  (`MAJOR.MINOR.PATCH`):
  - `MAJOR`: Backward-incompatible governance or principle removals or
    redefinitions.
  - `MINOR`: New principle or section added, or materially expanded guidance.
  - `PATCH`: Clarifications, wording improvements, typo fixes, or non-semantic
    refinements.

**Version**: 1.2.2 | **Ratified**: 2026-12-07 | **Last Amended**: 2026-12-08
