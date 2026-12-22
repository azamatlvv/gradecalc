"""gradecalc: find the score you need on the final exam to reach a target grade."""
import argparse
import math


def needed_score(current, weight, target):
    """Return the final exam score (0-100 scale) needed to reach the target.

    current: average of the work graded so far (0-100)
    weight:  share of the final exam in the course grade, in percent (above 0, up to 100)
    target:  course grade you want (0-100)

    A result of 0 means the target is already secured. A result above 100
    means the target cannot be reached. Bad input raises ValueError.
    """
    for name, value in (("current", current), ("weight", weight), ("target", target)):
        if not math.isfinite(value) or not 0 <= value <= 100:
            raise ValueError(f"{name} must be between 0 and 100")
    if weight == 0:
        raise ValueError("weight must be greater than 0")
    share = weight / 100
    score = (target - current * (1 - share)) / share
    # Round UP so the reported score is always enough; round(..., 6) removes float noise.
    return max(0.0, math.ceil(round(score * 100, 6)) / 100)


def main(argv=None):
    """Command line entry point."""
    parser = argparse.ArgumentParser(
        prog="gradecalc", description="Find the final exam score you need.")
    parser.add_argument("current", type=float, help="your average so far, 0-100")
    parser.add_argument("weight", type=float, help="weight of the final exam in percent")
    parser.add_argument("target", type=float, help="course grade you want, 0-100")
    args = parser.parse_args(argv)
    try:
        score = needed_score(args.current, args.weight, args.target)
    except ValueError as error:
        parser.error(str(error))
    if score > 100:
        print(f"Not reachable: you would need {score:.2f} on the final.")
    elif score == 0:
        print("Already secured: any final score is enough.")
    else:
        print(f"You need {score:.2f} on the final.")


if __name__ == "__main__":
    main()
