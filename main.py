from pathlib import Path


TEXT = (
    "Daily reset: Sit tall, feet flat. Look about 20 feet away for 20 seconds "
    "and blink. Take 3 easy breaths, letting each exhale run a little longer. "
    "Then do today's move. Keep it gentle. Stop if it hurts or you feel dizzy.\n"
    "Day 1: Look straight ahead. Slide your chin back slightly, hold 2 seconds, release. Do 5.\n"
    "Day 2: Let arms hang. Lift shoulders toward ears, then lower slowly. Do 5.\n"
    "Day 3: Elbows by ribs, palms up. Straighten fingers gently, then make loose fists. Do 8.\n"
    "Day 4: Elbows bent at sides. Draw shoulder blades slightly together, hold 3 seconds, release. Do 5.\n"
    "Day 5: Feet flat. Tip your pelvis slightly to round your low back, then return upright. Do 5.\n"
    "Day 6: Stand with knees soft. Shift weight gently from foot to foot 5 times each way.\n"
    "Day 7: Walk at an easy pace on a clear, level path for 1 minute."
)


if __name__ == "__main__":
    # The bounty limits entries to 1 to 1000 characters, counted before UTF-8 encoding.
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(1)

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(TEXT.encode("utf-8"))
