from statistics import mean, pstdev
from models import PreferredRole

def sort_by_skill(participants):
    return sorted(participants, key=lambda p: p.skill_score, reverse=True)
# reverse = True- descending order
#key = lambda p : give me this participants skill score
#equal skill participants keep their original relative order rather than being shuffled

def compute_team_sizes(num_participants, team_size=4):
    # return a list of ints, one per team, e.g. [4, 4, 4, 5] 
    num_teams = max(1, round(num_participants/ team_size))
    base_size = num_participants // num_teams
    extra = num_participants % num_teams

    return [base_size + 1 if i < extra else base_size for i in range(num_teams)]

def snake_draft(sorted_participants, num_teams):
    teams = [[] for _ in range(num_teams)]
    for i, p in enumerate(sorted_participants):
        round_num = i // num_teams
        position = i % num_teams
        if round_num % 2 == 0:
            team_index = position
        else:
            team_index = num_teams - 1 - position
        teams[team_index].append(p)
    return teams

def compute_team_metrics(teams):
    team_totals = [sum(p.skill_score for p in team) for team in teams]
    team_averages = [round(mean(p.skill_score for p in team), 2) for team in teams]
    balance_spread = round(pstdev(team_totals), 2)

    return {
        "team_totals": team_totals,
        "team_averages": team_averages,
        "balance_spread": balance_spread,
    }

#To count the roles on one team:
def count_roles(team):
    counts = {}
    for p in team:
        role = p.preferred_role
        counts[role] = counts.get(role, 0) + 1
    return counts

def balance_roles(teams, verbose=False):
    """Swap people between teams until no role differs by more than 1 across teams.

    Each step finds the role with the biggest gap, then picks the swap that keeps
    team skill totals as even as possible.

    Why it always finishes: we only swap in someone whose role the low team has more
    of than the high team. That makes the sum of squared role counts go down on every
    swap, and it can't go down forever. When team sizes differ by at most 1 (which
    snake_draft guarantees), such a swap always exists while a gap is 2 or more.
    """
    while True:
        role_counts = [count_roles(team) for team in teams]

        biggest_gap = 1
        swap_role = None

        for role in PreferredRole:
            counts_for_role = [counts.get(role, 0) for counts in role_counts]
            gap = max(counts_for_role) - min(counts_for_role)

            if gap > biggest_gap:
                biggest_gap = gap
                swap_role = role

        if swap_role is None:
            break

        swap = find_best_swap(teams, role_counts, swap_role)
        if swap is None:
            break

        high_team, low_team, person_out, person_in = swap

        if verbose:
            print(f"Swapping {person_in.name} <-> {person_out.name} to balance {swap_role.value}")

        high_team.remove(person_out)
        low_team.remove(person_in)
        high_team.append(person_in)
        low_team.append(person_out)

    return teams

def find_best_swap(teams, role_counts, role):
    """Return (high_team, low_team, person_out, person_in) with the lowest skill cost, or None."""
    counts_for_role = [counts.get(role, 0) for counts in role_counts]
    most, least = max(counts_for_role), min(counts_for_role)
    high_indexes = [i for i, count in enumerate(counts_for_role) if count == most]
    low_indexes = [i for i, count in enumerate(counts_for_role) if count == least]
    totals = [sum(p.skill_score for p in team) for team in teams]

    best_cost = None
    best_swap = None

    for h in high_indexes:
        for l in low_indexes:
            total_gap = totals[h] - totals[l]
            for person_out in teams[h]:
                if person_out.preferred_role != role:
                    continue
                for person_in in teams[l]:
                    other = person_in.preferred_role
                    # only take a role the low team has more of than the high team
                    if role_counts[l].get(other, 0) <= role_counts[h].get(other, 0):
                        continue
                    # how much this swap changes the spread of team totals (negative = more even)
                    moved = person_out.skill_score - person_in.skill_score
                    cost = moved * (moved - total_gap)
                    if best_cost is None or cost < best_cost:
                        best_cost = cost
                        best_swap = (teams[h], teams[l], person_out, person_in)

    return best_swap

def print_report(teams, metrics):
    for i, team in enumerate(teams):
        print(f"\nTeam {i+1} (average skill: {metrics['team_averages'][i]})")
        for p in team:
            experience_label = "experienced" if p.has_experience else "new"
            print(f"  - {p.name} ({p.preferred_role.value}, skill {p.skill_score}, {experience_label})")

    print(f"\nOverall balance spread: {metrics['balance_spread']}")
