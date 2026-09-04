from allocater import sort_by_skill, compute_team_sizes, snake_draft
from models import Participant, PreferredRole

def test_sort_by_skill_orders_descending():
    people = [
        Participant("A", 2, PreferredRole.DEVELOPER, False),
        Participant("B", 5, PreferredRole.DEVELOPER, False),
        Participant("C", 3, PreferredRole.DEVELOPER, False)

    ]
    result = sort_by_skill(people)
    assert result[0].skill_score == 5
    assert result[1].skill_score == 3
    assert result[2].skill_score == 2

def tst_compute_team_sizes_splits_evenly():
    sizes = compute_team_sizes(6, team_size=4)
    assert sizes == [3, 3]

def test_snake_draft_assigns_everyone():
    people = [
        Participant("A", 5, PreferredRole.DEVELOPER, False),
        Participant("B", 4, PreferredRole.DEVELOPER, False),
        Participant("C", 3, PreferredRole.DEVELOPER, False),
        Participant("D", 2, PreferredRole.DEVELOPER, False)
    ]

    teams = snake_draft(people, num_teams=2)
    total_people = sum(len(team) for team in teams)
    assert total_people == 4
    assert len(teams) == 2
