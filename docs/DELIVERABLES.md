# Student deliverables: what students actually produce

All examples below are fictional and synthetic, labeled SIMULATION. They show shape and rigor, not real customers, sales, or profit. Students store real work in their private folder; nothing here contains a real child's data.

## 1. Customer interview notes (SIMULATION)

Template: [templates/interview.md](../templates/interview.md).

```text
SIMULATION — roleplay with a family member, no external contact.
Date: fictional. Respondent: "Neighbor M" (invented).

Observed: Neighbor M described spending 15 minutes sorting
tournament team lists on paper.

Hypothesis: A one-page printed bracket saves 10 minutes.
Not yet checked: whether anyone else has this problem.

Contradicting result kept: Neighbor M said they would not
change their current paper method this month.
```

What reviewers look for: neutral questions, one observation, one unchecked hypothesis, and one result that disagrees.

## 2. Prototype (SIMULATION)

A Year 1 prototype is the smallest useful artifact, built with paper or local files. Example: a fictional tournament organizer using invented data.

- One-page bracket for 8 invented teams.
- Five invented player names, marked synthetic.
- Instructions a family member can follow in 20 minutes.
- Note: publication or payment is not required; simulation never counts as a sale.

## 3. Pricing model (SIMULATION)

Template: [templates/offer.md](../templates/offer.md), [templates/experiment.md](../templates/experiment.md).

```text
SIMULATION — arithmetic practice only, no real offer sent.

Scope: organize one fictional club bracket (2 hours, paper only).
Price hypothesis: US$0 (practice) or a fictional US$5 test price.
Costs: US$0 materials; 2 hours of time; US$0 delivery cost.
Stop rule: if setup takes longer than 30 minutes twice, simplify first.
Remedy: redo the bracket or refund before any dispute.
```

No earnings are promised. Prices are hypotheses tested in small supervised steps or simulation.

## 4. Financial records (SIMULATION)

Template: [templates/ledger.csv](../templates/ledger.csv). Guide: [docs/FINANCE.md](FINANCE.md).

```csv
id,date,category,amount,currency,usd_per_unit,mode,evidence
1,2026-01-01,revenue,100,USD,1,simulation,private-ref-sim-001
2,2026-01-02,opex,25,USD,1,simulation,private-ref-sim-002
```

These two fictional rows leave a US$75 educational cash-basis indicator.
The complete [practice ledger](../examples/ledger-demo.csv) is a separate
six-row example. It produces US$500 and lists US$10,000 of simulated investment
separately from the indicator.

Run the complete example from the repository root:

```sh
python3 scripts/ofs.py profit examples/ledger-demo.csv --simulation
```

Simulation rows never inflate real numbers. See [the guarantee explanation](GUARANTEE.md).

## 5. Final portfolio and defense

By Year 4, a student can show:

- 40 weekly deliverables (Year 1) plus ten four-week projects (Years 2–3).
- A reconciled ledger with supporting evidence filed privately.
- A standard operating procedure others can run ([templates/sop.md](../templates/sop.md)).
- A pitch and defense ([templates/pitch.md](../templates/pitch.md), [assessment](ASSESSMENT.md)).
- A written close-or-continue plan.

Graduation is the portfolio, defense, and demonstrated skills — with or without sales, and with simulation status visible.
