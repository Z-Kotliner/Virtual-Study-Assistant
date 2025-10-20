import re
from huggingface_hub import InferenceClient

# Dictionary containing subjects and their corresponding times
subjects = {}

# Progress of the study
completeness = 0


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
    global completeness
    if not subjects:
        return

    while True:
        print("Enter time spent studying:")
        actual_study = input()
        if re.match(r'^\d+$', actual_study):
            break

    completeness = int(actual_study) * 100 / sum(subjects.values())
    print(f"You have completed {min(completeness, 100):.2f}% of your planned study time.")


# Read the Hugging Face Token
def get_api_token():
    with open('../../.env', 'r') as fp:
        line = fp.read().strip()
        if '=' in line:
            hf_key, token = line.split('=', 1)
        else:
            hf_key, token = '', line
        return token


def generate_message():
    if not subjects:
        return

    hf_api_key = get_api_token()

    client = InferenceClient(token=hf_api_key)
    prompt = generate_prompt()

    response = client.chat.completions.create(
        model="Qwen/Qwen3-235B-A22B-Instruct-2507",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
    )

    if response.choices:
        message_content = response.choices[0].message.content
        print(message_content)
    else:
        print("No motivation message found in the response.")


def generate_prompt():
    return "I have to prepare for my {subjects} exams. I've completed {completeness:.2f}% of my curriculum. My motivation should be:".format(
        subjects=','.join(subjects.keys()), completeness=completeness)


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
