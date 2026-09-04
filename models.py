from enum import Enum

class PreferredRole(Enum):
    DEVELOPER ="Developer"
    DESIGNER = "Designer"
    BUSINESS = "Business"

class Participant:
    def __init__(self, name, skill_score, preferred_role, has_experience):
        if not (1 <= skill_score <= 5):
            raise ValueError(f"skill_score must be between 1 and 5, got {skill_score}")

        self.name = name
        self.skill_score = skill_score
        self.preferred_role = preferred_role
        self.has_experience = has_experience

    def __repr__(self):
        return f"Participant(name={self.name}, skill_score={self.skill_score}, preferred_role={self.preferred_role}, has_experience={self.has_experience})"


def load_sample_participants():
    return [
        Participant("Alex", 4, PreferredRole.DEVELOPER, True),
        Participant("Sam", 2, PreferredRole.DESIGNER, False),
        Participant("Jordan", 5, PreferredRole.DEVELOPER, True),
        Participant("Taylor", 1, PreferredRole.BUSINESS, False),
        Participant("Morgan", 3, PreferredRole.DESIGNER, True),
        Participant("Casey", 3, PreferredRole.BUSINESS, False),
    ]

if __name__ == "__main__":
    p = Participant("Alex", 4, PreferredRole.DEVELOPER, True)
    print(p)