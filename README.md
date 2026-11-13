# OpenFounderSchool

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](scripts/ofs.py)
[![No dependencies](https://img.shields.io/badge/dependencies-none-brightgreen.svg)](CONTRIBUTING.md)
[![English](https://img.shields.io/badge/docs-English-blue.svg)](README.en.md)

**Your founder school after school. Open, free, and powered by your own AI agent.**

Build something useful, talk to customers, learn to sell, and keep honest books. For families, students, and after-school clubs. All curriculum, guides, prompts, and tools are in English.

> [!NOTE]
> **Graduate with US$1M in profit or get your tuition back. Tuition is US$0.**
>
> This is our tuition promise with a sense of humor: the maximum refund is **US$0**. US$1M in cumulative profit is an extraordinarily ambitious goal, **not an assured outcome or an estimated probability of success**. Tools, materials, and business expenses may cost money and are not reimbursed. Read [the full explanation](docs/GUARANTEE.md).

## See it in 2 minutes

New here? Start with the visuals, then run the text demo locally. No account, backend, or purchase required.

| If you want... | Open this |
| --- | --- |
| The 160-week journey at a glance | [Four-year roadmap](docs/ROADMAP.md) |
| What a lesson feels like in an AI chat | [Sample lesson interface](docs/SAMPLE-LESSON.md) |
| What students actually produce | [Student deliverables](docs/DELIVERABLES.md) |
| The first 5-minute setup exchange | [Demo session](docs/DEMO.md) |

```text
Family uploads STARTER.md to a new Claude Project (SIMULATION, fictional example).

Family: Start OpenFounderSchool. Ask onboarding questions one at a time.
        Begin year 1, week 1 in simulation mode with a zero-dollar budget.

Coach:  Got it — simulation mode, US$0 budget, no external messages.
        First question: what alias should I use for the student?
        (Full script in docs/DEMO.md. No real students, customers, or sales.)
```

## Start today

1. Read [START HERE](START-HERE.md) with a parent or responsible adult.
2. Pick one platform below. You do not need all five; the curriculum is the same everywhere.
3. Use the [coach instructions](prompts/COACH.md) and [curriculum](curriculum/OVERVIEW.md). The [release](release/README.md) kits collect everything for upload without coding.
4. Say: **“Start OpenFounderSchool. Ask onboarding questions one at a time. Begin year 1, week 1 in simulation mode with a zero-dollar budget.”**

### Platform picker

| Platform | Best for | Start with |
| --- | --- | --- |
| [Grok Bot](adapters/grok-bot.md) | Families already using Grok who want one manually loaded bot | [Grok setup](adapters/grok-bot.md) |
| [Claude Project](adapters/claude-project.md) | Step-by-step project knowledge setup with starter upload | [Claude setup](adapters/claude-project.md) |
| [ChatGPT Work](adapters/chatgpt-work.md) | ChatGPT users who prefer project sources or a local folder | [ChatGPT setup](adapters/chatgpt-work.md) |
| [Pi](adapters/pi.md) | Lightweight local session prompt without project files | [Pi setup](adapters/pi.md) |
| [Hermes](adapters/hermes.md) | Running from this repository folder as working context | [Hermes setup](adapters/hermes.md) |

File upload and saving differ by platform. Guides were checked against public documentation on **October 28, 2026**. Interfaces, plans, terms, and access can change. Before use with a minor, an adult verifies provider eligibility, permissions, and data handling.

For agents with file access, open this repository as the working folder. Read [AGENTS.md](AGENTS.md); the platform guides explain what loads automatically and what you need to attach.

## Four-year path at a glance

160 weeks, 6 hours a week, 960 hours total. Week numbers are learning order, not calendar dates.

```mermaid
flowchart LR
    Y1["Year 1: Discover\nWeeks 1-40\nProblem, offer,\nprototype, test"] --> Y2["Year 2: Operate\nWeeks 41-80\nFocus, quality,\nservice, costs"]
    Y2 --> Y3["Year 3: Grow\nWeeks 81-120\nChannels, retention,\ndelegation"]
    Y3 --> Y4["Year 4: Hand off\nWeeks 121-160\nReconcile, defend,\nclose or continue"]
```

Full phase breakdown with weekly milestones: [docs/ROADMAP.md](docs/ROADMAP.md).

## What's included

| Material | Purpose |
| --- | --- |
| [Four-year path](curriculum/OVERVIEW.md) | 160 weeks, 6 hours a week; 960 hours total |
| [Roadmap visualization](docs/ROADMAP.md) | 160-week progression from discovering problems to handoff |
| [Sample lesson](docs/SAMPLE-LESSON.md) | Year 1, week 1 rendered as an AI chat, with objectives and criteria |
| [Student deliverables](docs/DELIVERABLES.md) | Synthetic examples: interviews, prototypes, pricing, ledger, portfolio |
| [Demo session](docs/DEMO.md) | Fictional first exchange loading the starter kit (SIMULATION) |
| [Year 1](curriculum/years/year-1.md) | 40 lessons with exercises, evidence, questions, and completion criteria |
| [Years 2–4](curriculum/years/year-2.md) | Weekly plans for operating, growing, and preparing a handoff |
| [Parent handbook](docs/PARENTS.md) / [student handbook](docs/STUDENTS.md) | Organization, permissions, and habits |
| [Mentors](mentors/README.md) | Eight AI coaching roles and a human mentor protocol |
| [Templates](templates/README.md) | Interviews, offers, experiments, numbers, decisions, and pitches |
| [Research](research/README.md) | Sources, YouTube inventory, notes, and coverage limitations |
| [Local tool](docs/CLI.md) | Create a private student folder, look up lessons, and calculate a profit indicator |
| [From exercise to business](docs/VENTURE-PLAYBOOK.md) | Selection, tests, pricing, capacity, and evidence-based growth |

## Designed for after school

Three 90-minute sessions and one 90-minute review: **6 hours a week**, 40 weeks a year. Fit the calendar around school, rest, and other activities. Move more slowly if needed. Suggested path for ages 14–18; younger students work through an adult with adapted activities. Before using any provider, the adult checks its current age requirements, authorized access, and terms. This repository does not grant access to third-party services.

This does not replace an accredited school or issue official diplomas. You can complete it with paper, local files, and simulations. Real sales are optional and require suitable organization and supervision. Assessment recognizes evidence and skills even when the business makes no sales.

## Cost and independence

- Original curriculum and code: **MIT**. Copy, modify, and redistribute them, including commercially, while retaining the license.
- No backend, central account, telemetry, cron, required newsletter, or project subscriptions. At rest: **0 AI calls and 0 database writes**.
- AI, hosting, and payment providers have their own terms and pricing. You do not need all five: choose one or work offline. See [budgeting](docs/COSTS.md).
- Independent project inspired by public [Founders School](https://founders.school/) materials. No affiliation with Founders School, Alpha School, or their mentors. This repository does not redistribute their private curriculum, books, videos, or complete transcripts. See [attribution](NOTICE.md).

<details>
<summary><strong>For contributors</strong></summary>

Python 3.10+; no external dependencies or network calls during normal use.

```sh
python3 scripts/ofs.py check
python3 -m unittest discover -s tests -v
python3 scripts/ofs.py pack
```

Read [CONTRIBUTING](CONTRIBUTING.md), [security](SECURITY.md), [validation limits](docs/VALIDATION.md), and the [quickstart](README.en.md).

</details>
