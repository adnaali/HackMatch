import sys
from models import load_sample_participants
from allocator import sort_by_skill, compute_team_sizes, snake_draft, balance_roles, compute_team_metrics, print_report
from data_loader import load_participants_from_csv


if __name__ == "__main__":
    if len(sys.argv) > 1:
        participants = load_participants_from_csv(sys.argv[1])
    else:
        participants = load_sample_participants()

    if not participants:
        sys.exit("No valid participants found - check the CSV columns and values.")

    sorted_participants = sort_by_skill(participants)

    team_sizes = compute_team_sizes(len(participants), team_size=4)
    teams = snake_draft(sorted_participants, len(team_sizes))
    teams = balance_roles(teams, verbose=True)
    metrics = compute_team_metrics(teams)

    print_report(teams, metrics)
