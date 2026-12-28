"""Find which output frames sample a clue at a constant forward speed."""

from argparse import ArgumentParser
from fractions import Fraction
from math import ceil


def visible_frames(source_in, clue_in, clue_out, length, speed):
    """Return a half-open range relative to the cut, or None for a missed clue."""
    step = Fraction(str(speed))
    if source_in < 0 or not 0 <= clue_in < clue_out or length <= 0 or step <= 0:
        raise ValueError("Use nonnegative frames, a nonempty clue, positive length and speed.")
    # Output n samples floor(source_in + n * step) at matching frame rates.
    first = max(0, ceil((clue_in - source_in) / step))
    stop = min(length, ceil((clue_out - source_in) / step))
    return (first, stop) if first < stop else None


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source_in", type=int, help="first source frame kept")
    parser.add_argument("clue_in", type=int, help="first source frame showing the clue")
    parser.add_argument("clue_out", type=int, help="first source frame after the clue")
    parser.add_argument("length", type=int, help="number of output frames")
    parser.add_argument("speed", help="positive speed multiplier such as 2 or 1/2")
    args = parser.parse_args()
    try:
        frames = visible_frames(**vars(args))
    except (ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    print("missed" if frames is None else f"output frames [{frames[0]}, {frames[1]})")
