import re

# Dictionary containing subjects and their corresponding times
subjects = {}


def read_schedule():
    while True:
        print("Enter subject name: ")
        subj = input()

        if subj == "":
            break

        while True:
            print(f"Enter time allocated for {subj}: ")
            duration = input()
            if re.match(r'^\d+$', duration):
                break

        subjects[subj] = int(duration)


def track_progress():
    if not subjects:
        return
    while True:
        print("Enter time spent studying:")
        actual_study = input()
        if re.match(r'^\d+$', actual_study):
            break
    progress = int(actual_study) * 100 / sum(subjects.values())
    print(f"You have completed {min(progress, 100):.2f}% of your planned study time.")


def print_studyplan():
    if not subjects:
        return

    print("Your study plan:")

    for subj, duration in subjects.items():
        print(f"{subj}: {duration} minutes")

    total_study = sum(subjects.values())
    total_break = (total_study // 45) * 15

    print(f"Total study time: {total_study} minutes")
    print(f"Total time including breaks: {total_break + total_study} minutes")


if __name__ == '__main__':
    read_schedule()
    print_studyplan()
    track_progress()
