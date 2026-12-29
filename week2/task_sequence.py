"""Example task: add two numbers. Copy this file and turn it into your own candidates.

Every task is two functions:
    generate(level, n, seed=0) -> list of {"question": str, "answer": ...}
    reward(problem, completion) -> float in [0, 1]

Keep generate() deterministic for a given (level, n, seed), so scorecards are comparable.
"""
import random
import re


def generate(level, n, seed=0):
    rng = random.Random(f"sequence-{level}-{seed}")
    problems = []

    if level not in (1, 2, 3):
        raise ValueError("level must be 1, 2, or 3")

    for _ in range(n):

        if level == 1:
            # Arithmetic progression: constant difference
            start = rng.randint(1, 20)
            difference = rng.randint(2, 10)

            sequence = [
                start + i * difference for i in range(5)
            ]
            answer = start + 5 * difference

        elif level == 2:
            # Geometric progression: constant multiplication
            start = rng.randint(1, 5)
            ratio = rng.randint(2, 4)

            sequence = [
                start * (ratio ** i) for i in range(5)
            ]
            answer = start * (ratio ** 5)

        else:
            # Square numbers with a starting offset
            start = rng.randint(1, 5)

            sequence = [
                (start + i) ** 2 for i in range(5)
            ]
            answer = (start + 5) ** 2

        question = (
          f"Find the next number in this sequence: "
          f"{', '.join(map(str, sequence))}, ?\n\n"
          f"Put your final answer inside <answer>...</answer> tags."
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
        return 1.0 if int(answer.replace(",", "")) == problem["answer"] else 0.0
    except ValueError:
        return 0.0
