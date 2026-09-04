import csv
from models import Participant, PreferredRole

def load_participants_from_csv(filepath):
    participants = []
    with open(filepath, newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        for row_number, row in enumerate(reader, start=2):
            try:
                name = row["Full Name"]
                skill_score = int(row["Skill Score"])
                preferred_role = PreferredRole(row["Preferred Role"].strip())
                has_experience = row["Experience"].strip().lower() == "yes"

                participants.append(Participant(name, skill_score, preferred_role, has_experience))

            except (ValueError, KeyError) as e:
                print(f"Skipping row {row_number}: {e}")
        return participants

if __name__ == "__main__":
    people = load_participants_from_csv("sample_participants.csv")
    for p in people:
        print(p)