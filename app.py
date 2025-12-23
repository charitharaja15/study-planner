import datetime
import random

class StudyPlanner:
    def __init__(self, subjects, study_hours):
        self.subjects = subjects
        self.study_hours = study_hours

    def plan_study(self):
        random.shuffle(self.subjects)

        study_time = self.study_hours / len(self.subjects)

        plan = []
        start_time = datetime.datetime.now()

        for subject in self.subjects:
            end_time = start_time + datetime.timedelta(hours=study_time)
            plan.append(
                (subject,
                 start_time.strftime("%H:%M"),
                 end_time.strftime("%H:%M"))
            )
            start_time = end_time

        return plan

def main():
    print("\n==============================")
    print("    SMART STUDY PLANNER ")
    print("==============================\n")

    subjects_input = input("Enter subjects (comma separated): ")
    subjects = [s.strip() for s in subjects_input.split(",")]

    study_hours = float(input("Enter total study hours: "))

    planner = StudyPlanner(subjects, study_hours)
    plan = planner.plan_study()

    print("\n Your Smart Study Plan:\n")
    for subject, start, end in plan:
        print(f"{subject} : {start} - {end}")

    print("\n Plan generated successfully!")


if __name__ == "__main__":
    main()
