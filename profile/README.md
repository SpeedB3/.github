# SpeedB3

This organisation holds the team's project repositories (the actual delivery work, whether for a client or for ourselves) and the team vaults, the shared repositories for everything reusable. Each project repo is scoped to one project and carries its own context, code, and documentation.

## Getting started

- **Access.** An organisation owner adds you and puts you in the teams for your work. Anyone with write access to a repository can open a pull request; only the `devs` and `devs-core` teams can merge one.
- **Where things are.** Each repository's README says what it is, how to set it up and where its documentation lives. The shared CI and merge rules are in [CI.md](https://github.com/SpeedB3/.github/blob/main/CI.md); what isn't built yet is in [future_step.md](https://github.com/SpeedB3/.github/blob/main/future_step.md).
- **A new repository.** Pick the prefix from the naming convention below, start the README from [README-TEMPLATE.md](https://github.com/SpeedB3/.github/blob/main/README-TEMPLATE.md), and add CI from the "SpeedB3 CI" starter workflow (see [CI.md](https://github.com/SpeedB3/.github/blob/main/CI.md)): until it has CI, nothing in it can merge.
- **Merging.** A pull request needs one code-owner approval, a green `ci-ok` on an up-to-date branch, and **Squash and merge**; details in [CI.md](https://github.com/SpeedB3/.github/blob/main/CI.md#merging-into-main).
- **Questions, bugs and requests.** Open an issue in the repository concerned.

## Team vaults

The team vaults are the team's libraries of client-agnostic assets: things we build once and carry from one engagement to the next. There is one repository per kind of asset, all named `team-vault-<kind>`:

| Vault | What it holds |
|---|---|
| [team-vault-skills](https://github.com/SpeedB3/team-vault-skills) | Skills, standards and frameworks, in two folders. `tech/` holds tools, scripts, automation, Claude Code skills, configuration baselines and reference implementations. `tech/skills/custom/` has the skills we wrote: `deep-review` (an exhaustive multi-agent code review loop), `document-review` (checks a finished deliverable before it is sent: claims against sources, numbers and names, confidential details, a fresh-reader test), `python-standards` (the house standard for Python tooling, with an audit script) and `vault-authoring` (the standard every skill and prompt in the vault follows). `tech/skills/public/` has third-party skills, vendored at a pinned commit with their licence. `strategy/` holds frameworks, analysis methods, playbooks, workshop formats and skills for strategy work. |
| [team-vault-templates](https://github.com/SpeedB3/team-vault-templates) | Project templates: reference pipelines, architectures and starter kits we generalise from one engagement and start the next one from. One top-level folder per template; the first is `document-case-pipeline` (sort, check and report on a package of documents for a case, then draft outputs for a person to approve). |
| [team-vault-openintel](https://github.com/SpeedB3/team-vault-openintel) | A catalogue of data sources by country and topic, open and paid: what each holds, how to get access, its licence, whether client work may use it and when to ask Legal. One file per source; the pages and a table are generated from them. |

Conventions for the vaults:

- A new **kind** of asset that doesn't fit an existing vault gets its own `team-vault-<kind>` repository. A new asset of an existing kind goes into that vault.
- **Skills are split by origin.** `skills/custom/` is for ours, each with a `SKILL.md`, a `CHANGELOG.md` and evals. `skills/public/` is for copies of other people's skills, kept verbatim with their licence and the commit they were taken from.
- **Per-language standards are skills named `<stack>-standards`.** `python-standards` is the first; `typescript-standards`, `go-standards` and so on follow the same shape. `deep-review` picks up any of them that is installed.
- **Templates are one folder per template**, named after what they do, never after a client.
- **Nothing in a vault is client-specific.** If something built in a project turns out to be reusable, strip the project-specific parts and move it to the right vault.

## Naming convention

Every repository name starts with a prefix that says what it is:

| Prefix | Use for | Example |
|---|---|---|
| `internal-` | Internal projects: tools, accelerators, and R&D we build for ourselves | `internal-GenAIFinOps` |
| `client-` | Client projects: delivery work for a specific client engagement | `client-<ProjectName>` |
| `team-vault-` | Team vaults: shared, client-agnostic libraries, one per kind of asset | `team-vault-skills` |

For projects, the prefix is followed by a short descriptive name in PascalCase, without spaces or extra hyphens. For vaults, it is followed by the kind of asset in lowercase kebab-case (`skills`, `templates`). `.github` has no prefix: it is the organisation's profile and shared configuration. A fork keeps its upstream name.

## README requirements

Every project repository has a README that starts with these sections, in this order:

| Section | Required for | What goes in it |
|---|---|---|
| **Description** | all projects | What the project is, the problem it solves, and who it is for, in a few sentences |
| **Scope** | all projects | What is in scope and what is explicitly out of scope, so the boundaries are clear to anyone picking it up |
| **Ownership** | client projects | The client organisation, the client-side owner or sponsor, and the SB3 owner accountable for the engagement |
| **Collaborators** | client projects | Who works on the project, on both sides, with their role |

Setup instructions, documentation maps, and anything else follow after these. A template is in [README-TEMPLATE.md](https://github.com/SpeedB3/.github/blob/main/README-TEMPLATE.md).

## Ground rules

- One project per repository. Do not mix client work and internal work in the same repo.
- Client repos must be private and contain nothing from another client.
- No credentials, tokens, or secrets in any repo. Use `.env` files that are gitignored.
- This `.github` repository is public, and so are its commit messages, branch names, pull requests and comments. None of them names a client, a client repository or an engagement, or says how a client repository is protected. Write "client repositories" instead; the details stay in the private repositories. CI blocks known client names on every pull request; reviewers check the rest.
- Every repo has a README that meets the requirements above and explains how to set the project up and where the documentation lives.

## Repositories

| Repository | What it is |
|---|---|
| [team-vault-skills](https://github.com/SpeedB3/team-vault-skills) | Vault: skills, standards and frameworks (see above). |
| [team-vault-templates](https://github.com/SpeedB3/team-vault-templates) | Vault: project templates (see above). |
| [team-vault-openintel](https://github.com/SpeedB3/team-vault-openintel) | Vault: data sources catalogue (see above). |
| [internal-ARK](https://github.com/SpeedB3/internal-ARK) | ARK (All Relevant Knowledge): a site where staff share reusable documents (proposals, case studies, architectures) with client names and personal details removed, plus a benchmark of search approaches. |
| [internal-GenAIFinOps](https://github.com/SpeedB3/internal-GenAIFinOps) | AI Cost Optimizer: what a client pays for AI today and what a different LLM offering would save, ranked on cost, task fit, speed and uptime. |
| [internal-MigrationFinOps](https://github.com/SpeedB3/internal-MigrationFinOps) | `agent-migrate`: a platform for migrating AI agents between agentic platforms, mostly automatic, verified by evaluation, explicit about where a human must act. |
| [internal-TeamWorkflowAutomation](https://github.com/SpeedB3/internal-TeamWorkflowAutomation) | Files Teams meeting transcripts into Notion with a Claude-written summary and opens the Linear follow-up ticket. |
| [.github](https://github.com/SpeedB3/.github) | This profile, the README template, and the shared CI/CD and merge rules every repository uses ([CI.md](https://github.com/SpeedB3/.github/blob/main/CI.md)). |

Client repositories are private and are not listed here.
