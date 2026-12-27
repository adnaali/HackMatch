from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

from allocator import sort_by_skill, compute_team_sizes, snake_draft, balance_roles, compute_team_metrics
from models import Participant, PreferredRole

app = FastAPI(title="HackMatch")

# What one person's data must look like
class SignUp(BaseModel):
    name: str
    skill_score: int = Field(ge=1, le=5)
    preferred_role: PreferredRole
    has_experience: bool = False


@app.get("/")
def home():
    return {"message": "HackMatch is running"}


@app.post("/allocate")
def allocate(sign_ups: list[SignUp], team_size: int = Query(default=4, ge=1)):
    if not sign_ups:
        raise HTTPException(status_code=400, detail="No participants sent")

    # 1. Turn the incoming data into your Participant objects
    people = [
        Participant(s.name, s.skill_score, s.preferred_role, s.has_experience)
        for s in sign_ups
    ]

    # 2. Run your existing algorithm
    num_teams = len(compute_team_sizes(len(people), team_size))
    teams = snake_draft(sort_by_skill(people), num_teams)
    balance_roles(teams)

    # 3. Send the result back
    return {
        "teams": [[p.name for p in team] for team in teams],
        "balance_spread": compute_team_metrics(teams)["balance_spread"],
    }