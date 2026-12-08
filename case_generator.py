import random

suspects = (
    "Nora",
    "Kyle",
    "June",
    "Ben",
    "Ms. Beth",
    "Mr. Gabe",
    "Mr. Chris",
)

jobs = {
    "Nora": "Student",
    "Kyle": "Student",
    "June": "Student",
    "Ben": "Student",
    "Ms. Beth": "Teacher",
    "Mr. Gabe": "Teacher",
    "Mr. Chris": "Principle",
}

settings = [
    {
        "item": "Trophy",
        "location": "Display Case",
        "event": "Science Fair",
        "time": "3pm to 4pm",
        "theft_time": "3:30 PM",
        "alibi": "3:00 PM",
        "pre_theft_time": "2:45 PM",
    },
    {
        "item": "Answer Sheet",
        "location": "Staff Room",
        "event": "Before Exams",
        "time": "12pm to 1pm",
        "theft_time": "12:45 PM",
        "alibi": "12:15 PM",
        "pre_theft_time": "12:00 PM",
    },
    {
        "item": "Electronics",
        "location": "Computer Lab",
        "event": "Computer Class",
        "time": "1pm to 2pm",
        "theft_time": "1:45 PM",
        "alibi": "1:15 PM",
        "pre_theft_time": "1:00 PM",
    },
    {
        "item": "Lab Equipment",
        "location": "Science Lab",
        "event": "Physics Class",
        "time": "10am to 11am",
        "theft_time": "10:45 AM",
        "alibi": "10:15 AM",
        "pre_theft_time": "10:00 AM",
    },
    {
        "item": "Money Box",
        "location": "Front Desk",
        "event": "Fundraiser",
        "time": "12pm to 1pm",
        "theft_time": "12:30 PM",
        "alibi": "12:00 PM",
        "pre_theft_time": "11:45 AM",
    },
    {
        "item": "Phone",
        "location": "Classroom",
        "event": "Lunch Break",
        "time": "11am to 12pm",
        "theft_time": "11:45 AM",
        "alibi": "11:15 AM",
        "pre_theft_time": "11:00 AM",
    },
    {
        "item": "Prototype",
        "location": "Workshop",
        "event": "IT Competition",
        "time": "4pm to 5pm",
        "theft_time": "4:45 PM",
        "alibi": "4:15 PM",
        "pre_theft_time": "4:00 PM",
    },
]
claims = [
    "the hallway",
    "the cafeteria",
    "the library",
    "the gym",
    "the auditorium",
    "the parking lot",
    "the classroom",
    "the front office",
    "the bathroom",
    "the stairwell",
]
questions = {
    "Q1": "Where were you between {time}?",
    "Q2": "Did you see anyone near the {location}?",
    "Q3": "When did you last see the {item}?",
    "Q4": "Why would someone take the {item}?",
    "Q5": "Who else had access to the {location}?",
    "Q6": "Did you leave at any point?",
    "Q7": "Were you alone the whole time?",
    "Q8": "Who did you talk to?",
    "Q9": "Did anyone seem upset?",
}

templates = {
    # Q1: "Where were you between {time}?"
    "Q1": {
        "liar": "I left at {alibi}. I had somewhere to be.",
        "witness": "I was in {claim}. I was there the whole time.",
        "innocent": "I was in {claim}. I didn't leave.",
        "red_herring": "I was in {claim}. Mostly. I stepped out for a bit.",
    },
    # Q2: "Did you see anyone near the {location}?"
    "Q2": {
        "liar": "No. I wasn't anywhere near it.",
        "witness": "Yes — I saw {liar} near the {location} around {theft_time}.",
        "innocent": "No, I didn't see anyone.",
        "red_herring": "I saw a few people around, but nothing suspicious.",
    },
    # Q3: "When did you last see the {item}?"
    "Q3": {
        "liar": "I don't remember. I wasn't paying attention to it.",
        "witness": "Earlier, around {pre_theft_time}. It was still there.",
        "innocent": "Earlier, I think. I didn't look closely.",
        "red_herring": "Earlier in the day. It seemed fine then.",
    },
    # Q4: "Why would someone take the {item}?"
    "Q4": {
        "liar": "I don't know. Some people care too much about these things.",
        "witness": "I have no idea. It doesn't make sense to me.",
        "innocent": "I couldn't say. I don't know why anyone would.",
        "red_herring": "Look, I know how this looks, but I didn't take it.",
    },
    # Q5: "Who else had access to the {location}?"
    "Q5": {
        "liar": "I wouldn't know. I don't keep track of things like that.",
        "witness": "A few people, I think. I wasn't paying attention.",
        "innocent": "I don't know. I wasn't paying attention.",
        "red_herring": "Why are you asking me? I don't know who had access.",
    },
    # Q6: "What time did you arrive?"
    "Q6": {
        "liar": "Earlier. I don't remember exactly.",
        "witness": "Before it started. I was there early to help.",
        "innocent": "I don't remember exactly. Sometime before it started.",
        "red_herring": "Why does that matter? I was there on time.",
    },
    # Q7: "Did you leave at any point?"
    "Q7": {
        "liar": "I left at {alibi}. I had somewhere to be.",
        "witness": "No, I stayed until the end.",
        "innocent": "No, I was there the whole time.",
        "red_herring": "I stepped out for a minute. Just for air. Why?",
    },
    # Q8: "Were you alone the whole time?"
    "Q8": {
        "liar": "Mostly. I wasn't watching anyone.",
        "witness": "No, there were people around. I was busy.",
        "innocent": "Yes. I wasn't really talking to anyone.",
        "red_herring": "I was alone. Why does that matter?",
    },
    # Q9: "Who did you talk to?"
    "Q9": {
        "liar": "A few people. Nothing important.",
        "witness": "I talked to a couple of people. It was a busy day.",
        "innocent": "I don't remember. Nobody in particular.",
        "red_herring": "Why? I talked to a few people. That's not a crime.",
    },
    # Q10: "Did anyone seem upset?"
    "Q10": {
        "liar": "No. Everyone seemed normal.",
        "witness": "Not really. People were just busy.",
        "innocent": "I wasn't paying attention.",
        "red_herring": "I don't know what you mean. I wasn't watching anyone.",
    },
}

REQUIRED = ["Q1", "Q2", "Q3", "Q4"]
OPTIONAL = ["Q5", "Q6", "Q7", "Q8", "Q9"]

random_suspects = random.sample(suspects, k=5)


# Helper functions
def to_minutes(time: str):
    time_part, ampm = time.strip().rsplit(" ", 1)
    hours, minutes = time_part.split(":")
    hour = int(hours) % 12
    minute = int(minutes)

    if ampm.upper() == "PM":
        hour += 12

    return hour * 60 + minute


def get_role(name, case):
    if case["liar"] == name:
        return "liar"
    elif case["witness"] == name:
        return "witness"
    elif case["red_herring"] == name:
        return "red_herring"
    else:
        return "innocent"


def fill(template, case, claim):
    return template.format(
        alibi=case["alibi"],
        claim=claim,
        liar=case["liar"],
        location=case["setting"]["location"],
        pre_theft_time=case["pre_theft_time"],
        theft_time=case["theft_time"],
        time=case["setting"]["time"],
        item=case["setting"]["item"],
    )


def build_dialogue(case):
    dialogue = {}

    for suspect in suspects:
        suspect_role = get_role(suspect, case)
        suspect_claim = case["claims"][suspect]
        entries = []

        for questionid in case["questions"]:
            question = questions[questionid]
            sentence = templates[questionid][suspect_role]

            filled_answer = fill(sentence, case, suspect_claim)
            filled_question = fill(question, case, suspect_claim)

            entries.append({"q": filled_question, "a": filled_answer})
        dialogue[suspect] = entries

    return dialogue


def generate_case():
    setting = random.choice(settings)
    roled_people = {}
    suspect_claims = {}
    liar, witness, red_herring = random.sample(random_suspects, k=3)
    liar_claims = []
    roled_people["Liar"] = liar
    roled_people["Witness"] = witness
    roled_people["Red Herring"] = red_herring

    question_set = REQUIRED + random.sample(OPTIONAL, k=3)

    for claim in claims:
        if claim != setting["location"]:
            liar_claims.append(claim)
        else:
            continue

    for people in suspects:
        if people != liar:
            suspect_claims[people] = random.choice(claims)
        else:
            suspect_claims[people] = random.choice(liar_claims)

    case = {
        "setting": {
            "item": setting.get("item"),
            "location": setting.get("location"),
            "event": setting.get("event"),
            "time": setting.get("time"),
        },
        "liar": liar,
        "witness": witness,
        "red_herring": red_herring,
        "theft_time": setting.get("theft_time"),
        "pre_theft_time": setting.get("pre_theft_time"),
        "alibi": setting.get("alibi"),
        "claims": suspect_claims,
        "questions": question_set,
    }

    case["dialogue"] = build_dialogue(case)

    return case
