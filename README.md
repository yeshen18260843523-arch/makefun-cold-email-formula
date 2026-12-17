[![make.fun · u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![make.fun · u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/yeshen18260843523-arch/makefun-cold-email-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![make.fun · u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/yeshen18260843523-arch/makefun-cold-email-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

# Cold Email Formula Any Sales Team Can Send

A copy-and-fill formula under 1000 characters: three subject variants, a trigger-based opener with placeholders, a low-friction 15-minute call to action with an easy out, and a day-3 follow-up that offers a teardown instead of repeating the pitch. The program checks the budget, placeholders, CTA, and follow-up before writing the entry.

## Run

```bash
python3 main.py
```

It prints the formula and its character count, and writes the entry to `/output/entry.txt` (falling back to `entry.txt` beside the script when `/output` is not writable).

## Entry

Subject options: "Quick idea for {company}'s {pain_point}" / "{first_name}, worth a look?" / "How {similar_company} cut {metric} by {result}"
Hi {first_name} — noticed {specific_trigger} at {company}. Most {role} teams tell us {pain_point} eats {hours} hours a week.
We help teams like {similar_company} fix that by {one_line_mechanism}, without {common_objection}.
Open to a 15-minute look at how it'd work for {company}? If not, I'll close the loop.
— {sender}
Follow-up (day 3): {first_name}, floating this back up — happy to send a 2-minute teardown of {specific_trigger} instead of a call. Worth it?
