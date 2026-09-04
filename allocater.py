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

def balance_roles(teams, max_passes=10):
    for _ in range(max_passes):
        role_counts = [count_roles(team) for team in teams]

        biggest_gap = 1
        swap_role = None
        high_team_index = None
        low_team_index = None

        for role in PreferredRole:
            counts_for_role = [counts.get(role, 0) for counts in role_counts]
            high = counts_for_role.index(max(counts_for_role))
            low = counts_for_role.index(min(counts_for_role))
            gap = max(counts_for_role) - min(counts_for_role)

            if gap > biggest_gap:
                biggest_gap = gap
                swap_role = role
                high_team_index = high
                low_team_index = low

        if swap_role is None:
            break

        high_team = teams[high_team_index]
        low_team = teams[low_team_index]

        person_to_move_out = next(p for p in high_team if p.preferred_role == swap_role)

        candidates = [p for p in low_team if p.preferred_role != swap_role]
        best_match = min(candidates, key=lambda p: abs(p.skill_score - person_to_move_out.skill_score))

        print(f"Swapping {best_match.name} <-> {person_to_move_out.name} to balance {swap_role.value}")

        high_team.remove(person_to_move_out)
        low_team.remove(best_match)
        high_team.append(best_match)
        low_team.append(person_to_move_out)

    return teams

def print_report(teams, metrics):
    for i, team in enumerate(teams):
        print(f"\nTeam {i+1} (average skill: {metrics['team_averages'][i]})")
        for p in team:
            experience_label = "experienced" if p.has_experience else "new"
            print(f"  - {p.name} ({p.preferred_role.value}, skill {p.skill_score}, {experience_label})")

    print(f"\nOverall balance spread: {metrics['balance_spread']}")


