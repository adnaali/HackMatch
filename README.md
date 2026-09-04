# HackMatch

Hackathon teams are usually formed one of two ways - participants self-select into groups or organisers manually assemble them from signup data. Every hackathon I've helped organise has run into the same issue, whichever method we used, some teams end up stacked with experienced developers, others end up short.

HackMatch replaces that guesswork with an actual data-driven allocation algorithm built for society hackathons, sorting real signups into fair teams.

## What it does

Give it a CSV of participants (name, self-rated skill (1-5), preferred role, experience level), and it:

- Sorts everyone by skill
- Deals them into teams using a Snake draft - like picking teams in sport, the pick order reverses each round so no single team just scoops up all the top players.
- Runs a second pass balancing roles across teams, choosing swaps between similarly skilled participants to minimise the impact on skill balance.
- Outputs a clean report: each team's average skill, plus one number showing how balanced the whole draft turns out.

## Validation

HackMatch was used for real signups at a hackathon - roughly 200 participants, replacing what had previously been a manual team assembly or random online team generator. Random assignment turned out to solve less than it seemed to: it removed the bias of manual picking, but still ignored skill and experience entirely, so teams came out just as unevenly matched as before. Across the 50 teams HackMatch produced, it cut that imbalance by 80.6%: team skills varied far less under HackMatch (a standard deviation of 0.55) than under random allocation (2.84), showing that HackMatch produced more evenly matched teams than random allocation on the same participant dataset.
