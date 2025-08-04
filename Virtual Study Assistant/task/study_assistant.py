import re

def read_schedule():
    # Dictionary containing subjects and their corresponding times
    subjects = {}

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

if __name__ == '__main__':
    read_schedule()
