"""Compare HackMatch with random allocation.

python3 benchmark.py             200 made-up participants
python3 benchmark.py form.csv    your own sign-up data

Only prints summary numbers, never names.
"""
import random
import sys
from statistics import mean, pstdev

from allocator import sort_by_skill, compute_team_sizes, snake_draft, balance_roles, count_roles
from data_loader import load_participants_from_csv
from models import Participant, PreferredRole

RANDOM_RUNS = 1000

def make_participants(count=200, seed=1):
    rng = random.Random(seed)
    roles = list(PreferredRole)
    return [
        Participant(f"P{i}", rng.randint(1, 5), rng.choices(roles, weights=[60, 20, 20])[0], False)
        for i in range(count)
    ]

def skill_spread(teams):
    """Standard deviation of team skill totals. Lower = fairer."""
    return pstdev(sum(p.skill_score for p in team) for team in teams)

def role_gap(teams):
    """Biggest difference in any one role between two teams. Lower = better mix."""
    gaps = []
    for role in PreferredRole:
        counts = [count_roles(team).get(role, 0) for team in teams]
        gaps.append(max(counts) - min(counts))
    return max(gaps)

def random_teams(participants, num_teams, rng):
    shuffled = participants[:]
    rng.shuffle(shuffled)
    return snake_draft(shuffled, num_teams)  # already shuffled, so this just deals them out

if __name__ == "__main__":
    if len(sys.argv) > 1:
        participants = load_participants_from_csv(sys.argv[1])
    else:
        participants = make_participants()

    if not participants:
        sys.exit("No valid participants found - check the CSV columns and values.")

    num_teams = len(compute_team_sizes(len(participants)))
    rng = random.Random(0)
    random_runs = [random_teams(participants, num_teams, rng) for _ in range(RANDOM_RUNS)]
    random_spread = mean(skill_spread(teams) for teams in random_runs)
    random_gap = mean(role_gap(teams) for teams in random_runs)

    teams = snake_draft(sort_by_skill(participants), num_teams)
    draft_spread, draft_gap = skill_spread(teams), role_gap(teams)
    balance_roles(teams)
    final_spread, final_gap = skill_spread(teams), role_gap(teams)

    print(f"{len(participants)} participants, {num_teams} teams, random = average of {RANDOM_RUNS} runs\n")
    print(f"{'Stage':<22}{'Skill spread':>14}{'Role gap':>10}")
    print(f"{'Random':<22}{random_spread:>14.2f}{random_gap:>10.2f}")
    print(f"{'Snake draft':<22}{draft_spread:>14.2f}{draft_gap:>10}")
    print(f"{'After role balancing':<22}{final_spread:>14.2f}{final_gap:>10}")
    if random_spread > 0:
        print(f"\nSkill spread reduced by {1 - final_spread / random_spread:.0%} compared with random")
