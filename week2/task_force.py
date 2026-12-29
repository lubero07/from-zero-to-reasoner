"""Example task: add two numbers. Copy this file and turn it into your own candidates.

Every task is two functions:
    generate(level, n, seed=0) -> list of {"question": str, "answer": ...}
    reward(problem, completion) -> float in [0, 1]

Keep generate() deterministic for a given (level, n, seed), so scorecards are comparable.
"""
import random
import re


def generate(level, n, seed=0):
    rng = random.Random(f"force-{level}-{seed}")
    problems = []

    if level not in (1, 2, 3):
        raise ValueError("level must be 1, 2, or 3")

    for _ in range(n):

        if level == 1:
            # Given mass and acceleration, calculate force
            mass = rng.randint(1, 20)
            acceleration = rng.randint(1, 10)

            question = (
                f"An object has a mass of {mass} kg and "
                f"accelerates at {acceleration} m/s^2. "
                f"Calculate the force acting on it in Newtons."
                f"\n\nPut your final answer inside <answer>...</answer> tags."
            )
            answer = mass * acceleration

        elif level == 2:
            # Given force and mass, calculate acceleration
            mass = rng.randint(1, 20)
            acceleration = rng.randint(1, 15)
            force = mass * acceleration

            question = (
                f"An object of mass {mass} kg experiences "
                f"a force of {force} N. "
                f"Calculate its acceleration in m/s^2."
                f"\n\nPut your final answer inside <answer>...</answer> tags."
            )
            answer = acceleration

        else:
            # Calculate net force from opposite directions
            right_force = rng.randint(20, 100)
            left_force = rng.randint(1, right_force - 1)

            question = (
                f"An object experiences a force of {right_force} N "
                f"towards the right and {left_force} N towards the left. "
                f"Taking right as positive, calculate the net force in Newtons."
                f"\n\nPut your final answer inside <answer>...</answer> tags."
            )
            answer = right_force - left_force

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

    match = re.search(r"-?\d+(?:\.\d+)?", answer.replace(",", ""))

    if match is None:
        return 0.0

    predicted = float(match.group())
    expected = float(problem["answer"])

    return 1.0 if predicted == expected else 0.0