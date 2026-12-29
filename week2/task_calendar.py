"""Example task: add two numbers. Copy this file and turn it into your own candidates.

Every task is two functions:
    generate(level, n, seed=0) -> list of {"question": str, "answer": ...}
    reward(problem, completion) -> float in [0, 1]

Keep generate() deterministic for a given (level, n, seed), so scorecards are comparable.
"""
import random
import re
import datetime

def generate(level, n, seed=0):
    rng = random.Random(f"calendar-{level}-{seed}")
    problems = []

    if level not in (1, 2, 3):
        raise ValueError("level must be 1, 2, or 3")

    weekdays = [
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"
    ]

    for _ in range(n):

        if level == 1:
            # Given a weekday, find the weekday after N days
            start_day = rng.randint(0, 6)
            days = rng.randint(1, 100)

            answer = weekdays[(start_day + days) % 7]

            question = (
                f"If today is {weekdays[start_day]}, "
                f"what day of the week will it be after {days} days?"
                f"\n\nPut your final answer inside <answer>...</answer> tags."
            )

        elif level == 2:
            # Given a date, find its weekday
            year = rng.randint(2000, 2035)
            start = datetime.date(year, 1, 1)
            end = datetime.date(year, 12, 31)

            random_days = rng.randint(0, (end - start).days)
            date = start + datetime.timedelta(days=random_days)

            answer = date.strftime("%A")

            question = (
                f"What day of the week was {date.strftime('%d %B %Y')}?"
                f"\n\nPut your final answer inside <answer>...</answer> tags."
            )

        else:
            # Date arithmetic involving leap years
            year = rng.choice(list(range(2000, 2037, 4)))
            month = rng.randint(1, 12)

            if month == 2:
                day = rng.randint(1, 29)
            else:
                day = rng.randint(
                    1,
                    (datetime.date(year, month % 12 + 1, 1)
                     - datetime.timedelta(days=1)).day
                )

            start_date = datetime.date(year, month, day)
            days = rng.randint(60, 400)
            target_date = start_date + datetime.timedelta(days=days)

            answer = target_date.strftime("%A")

            question = (
                f"What day of the week will it be {days} days "
                f"after {start_date.strftime('%d %B %Y')}? "
                f"Consider leap years."
                f"\n\nPut your final answer inside <answer>...</answer> tags."
            )

        problems.append({
            "question": question,
            "answer": answer
        })

    return problems



def extract_answer(completion):
    """The text inside the last <answer>...</answer>, or None."""
    found = re.findall(r"<answer>(.*?)</answer>", completion, re.DOTALL)
    return found[-1].strip() if found else None


def reward(problem, completion):
    answer = extract_answer(completion)
    if answer is None:
        return 0.0
    try:
        return 1.0 if answer.strip().lower() == problem["answer"].lower() else 0.0
    except ValueError:
        return 0.0
