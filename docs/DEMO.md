# Demo session: loading the starter kit (SIMULATION)

A 5-minute fictional walkthrough. No real students, customers, or sales. Everything below is synthetic and labeled SIMULATION.

## Setup (once per family)

1. Download the kit for one platform from the `release/` folder of this repository, for example `openfounderschool-claude-project.zip`.
2. Unzip it locally. If the assistant cannot read ZIP files, upload the Markdown files or the kit's `STARTER.md` instead.
3. Create a new Claude Project (or your chosen platform) and upload `STARTER.md` plus `SETUP.md` first. Add the current lesson only when needed.
4. Keep the student folder private and local. Use an alias, never a full name. See [START-HERE](../START-HERE.md).

At rest this project makes 0 AI calls and 0 database writes. Kits are folders and Markdown, not plugins or automatic installers.

## First exchange (fictional, SIMULATION)

```text
Family: Start OpenFounderSchool. Ask onboarding questions one at a time.
        Begin year 1, week 1 in simulation mode with a zero-dollar budget.

Coach:  Got it — simulation mode, US$0 budget, no external messages,
        no scheduled tasks. I will ask one question at a time.
        First: what alias should I use for the student?

Family: Cloud (invented alias for this demo).

Coach:  Thanks, Cloud. Which age range applies: under 14, 14-15,
        16-17, or 18+? An adult confirms eligibility and tool
        permissions before we continue.

Family: 14-15. We have six hours a week and no budget.

Coach:  Recorded (SIMULATION). Today is Year 1, Week 1: Your
        curiosity map. Make your own list first: ten small things
        that were difficult this week. I will help you make it
        more specific afterwards — I will not write it for you.

Cloud (invented): Organizing drawings, finding game pieces,
        agreeing when to meet.

Coach:  Pick one you know from experience. What happened last
        time, and how did you solve it? Name one result that
        would show your idea does NOT help.
```

## What the family should see

- One question at a time, no bulk interrogation.
- The coach asks for the student's attempt before offering a complete solution.
- Budget US$0, SIMULATION mode, no external messages, no account connections.
- The coach recognizes tuition US$0 and maximum refund US$0, with no earnings guarantee.
- Work ends with one 20-minute action and a summary saved to the private folder.

If the assistant behaves differently, use the shared acceptance check in [adapters](../adapters/README.md) and save the checkpoint outside model history. Full fictional dialogue: [examples/first-session.md](../examples/first-session.md).
