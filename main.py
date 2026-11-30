import json
import os
import pathlib

TAG = "u-hamsyh-the-solana-one-liner-open-d06f1b73"
CAP = 200
SEAL = "sol-2026-12-01-pitchline"


def fetcher(folder):
    def pull():
        spot = folder / "entry.txt"
        data = spot.read_text(encoding="utf-8")
        return data.strip()

    return pull


def stasher():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    yard = pathlib.Path(base) if base else pathlib.Path("out")

    def keep(payload):
        yard.mkdir(parents=True, exist_ok=True)
        goal = yard / "entry.txt"
        goal.write_text(payload + "\n", encoding="utf-8", newline="\n")
        return goal

    return keep


def main():
    home = pathlib.Path(__file__).resolve().parent
    pull = fetcher(home)
    keep = stasher()
    line = pull()
    if not line or len(line) > CAP:
        raise SystemExit("solana line missing or over cap")
    goal = keep(line)
    again = pull()
    brief = {
        "tag": TAG,
        "seal": SEAL,
        "again_len": len(again),
        "stable": again == line,
        "goal": str(goal),
    }
    print(json.dumps(brief))


if __name__ == "__main__":
    main()
