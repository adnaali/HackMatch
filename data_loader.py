import csv
from models import Participant, PreferredRole

def load_participants_from_csv(filepath):
    participants = []
    with open(filepath, newline="", encoding="utf-8-sig") as csvfile:
        reader = csv.DictReader(csvfile)
        for row_number, row in enumerate(reader, start=2):
            try:
                # the real sign-up form exports "Full Name", the sample file uses "Name"
                name = row["Full Name"] if "Full Name" in row else row["Name"]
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
