"""Check one cue against a supplied reading rate and the next boundary."""

from argparse import ArgumentParser
from fractions import Fraction
from math import ceil


def check_cue(count, cps, start_ms, end_ms, until_ms):
    """Use the project's character count. The end and boundary are exclusive."""
    rate = Fraction(str(cps))
    if count <= 0 or rate <= 0 or not 0 <= start_ms < end_ms or until_ms <= start_ms:
        raise ValueError("Use positive counts and rates, with end and boundary after start.")
    earliest_end = start_ms + ceil(count * 1000 / rate)
    if earliest_end > until_ms:
        return "no fit", earliest_end
    if end_ms > until_ms:
        return "crosses boundary", earliest_end
    return ("too short" if end_ms < earliest_end else "fits"), earliest_end


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("count", type=int, help="characters under the project counting rule")
    parser.add_argument("cps", help="maximum characters per second")
    parser.add_argument("start_ms", type=int)
    parser.add_argument("end_ms", type=int)
    parser.add_argument("until_ms", type=int, help="latest allowed end in milliseconds")
    args = parser.parse_args()
    try:
        status, required = check_cue(**vars(args))
    except (ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(f"{status} | earliest end {required} ms")
