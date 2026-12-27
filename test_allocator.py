import random

import pytest

from allocator import sort_by_skill, compute_team_sizes, snake_draft, balance_roles, count_roles
from data_loader import load_participants_from_csv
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

def test_compute_team_sizes_splits_evenly():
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


def make_people(count, seed):
    rng = random.Random(seed)
    return [
        Participant(f"P{i}", rng.randint(1, 5), rng.choice(list(PreferredRole)), False)
        for i in range(count)
    ]

def biggest_role_gap(teams):
    gaps = []
    for role in PreferredRole:
        counts = [count_roles(team).get(role, 0) for team in teams]
        gaps.append(max(counts) - min(counts))
    return max(gaps)

@pytest.mark.parametrize("count", [5, 7, 23, 100, 200, 203])
@pytest.mark.parametrize("seed", range(5))
def test_balance_roles_evens_out_every_role(count, seed):
    # 200 people needs more than 10 swaps, which the old max_passes=10 limit cut short
    people = make_people(count, seed)
    teams = snake_draft(sort_by_skill(people), len(compute_team_sizes(count)))
    sizes_before = [len(team) for team in teams]

    balance_roles(teams)

    assert biggest_role_gap(teams) <= 1
    assert [len(team) for team in teams] == sizes_before
    assert sorted(p.name for team in teams for p in team) == sorted(p.name for p in people)

@pytest.mark.parametrize("name_column", ["Name", "Full Name"])
def test_csv_loads_with_either_name_column(tmp_path, name_column):
    path = tmp_path / "people.csv"
    path.write_text(f"{name_column},Skill Score,Preferred Role,Experience\nAlex,4,Developer,Yes\n")

    people = load_participants_from_csv(path)

    assert [p.name for p in people] == ["Alex"]

def test_csv_skips_invalid_rows(tmp_path):
    path = tmp_path / "people.csv"
    path.write_text("Name,Skill Score,Preferred Role,Experience\nAlex,4,Developer,Yes\nSam,9,Designer,No\n")

    people = load_participants_from_csv(path)

    assert [p.name for p in people] == ["Alex"]
