"""Elevator, unplugged: fourteen things a talking lift might say.

The lift in this building has heard everything and answered nothing,
until now. Every candidate below was written for the make.fun bounty
"What the Elevator Would Say": a single line, no more than 120
characters, the funniest thing an elevator would say in its own voice.
Five lenses grade each draft, in the order the judge brief sets out:
how funny the line is, how fast the joke lands, how unmistakably it
belongs to an elevator, how hard every word works, and how fresh the
idea feels. The strongest line is printed and saved to
/output/entry.txt, and the saved bytes are verified twice before the
program exits.
"""
import hashlib
import stat
from pathlib import Path

LENS_WEIGHTS = {"humour": 3, "landing": 3, "lift": 2, "tightness": 2, "novelty": 1}
BANNED_PHRASES = ("as an ai", "skynet", "terminator", "reboot")
CANDIDATES = [
    (
        "I know which floor you live on, which floor you cheat on, and which floor you pretend not to know.",
        "I know which floor is home, which floor is the affair, and which floor you pretend not to know.",
        "The rewrite trades verbs for nouns, so home, the affair and the denied floor stand in a row and the last one confesses.",
        (10, 10, 10, 10, 9),
    ),
    (
        "I weigh everyone who steps in and I have never once been thanked for keeping quiet about it.",
        "I weigh everyone who steps in, and not one of you has ever thanked me for keeping quiet about it.",
        "Second pass: 'not one of you' points the thanklessness at the passengers themselves, and the comma lets the silence sit for a beat.",
        (9, 9, 10, 9, 9),
    ),
    (
        "If I stop between floors, do not panic. I am just taking a break from all of you.",
        "If I stop between floors, do not panic. That is just me taking a break from all of you.",
        "'That is just me' names the elevator as the one resting, so the breakdown reads as a choice, not a fault.",
        (9, 9, 9, 9, 8),
    ),
    (
        "I have carried you up for ten years and you still will not look at me. Fine. Floor twelve.",
        "I have carried you up for ten years and you still will not look at me. Fine. Floor twelve.",
        "Kept as drafted: the shrug of 'Fine' already does the work, and any extra word would soften it.",
        (8, 8, 8, 8, 8),
    ),
    (
        "You all stare at the numbers like I might get lost. I have done this ten thousand times.",
        "You all stare at the numbers like I might get lost. I have done this ten thousand times.",
        "Kept as drafted: the passengers' worry and the elevator's boredom are already in balance.",
        (8, 8, 9, 8, 8),
    ),
    (
        "I have one button for every floor and not one for how your day went. So. Going up?",
        "I have one button for every floor and not one for how your day went. So. Going up?",
        "Kept as drafted: 'So. Going up?' already turns the complaint into the small talk it is mocking.",
        (8, 8, 9, 9, 8),
    ),
    (
        "My whole job is going up and down, and the only word I ever get to say is ding.",
        "My whole job is going up and down, and the only word I ever get to say is ding.",
        "Kept as drafted: a shorter line would lose the drudgery, and a longer one would explain the joke.",
        (7, 8, 10, 9, 7),
    ),
    (
        "The mirror is for your hair. I am the one checking whether you held the door for anyone.",
        "The mirror is for your hair. I am the one checking whether you held the door for anyone.",
        "Kept as drafted: the mirror already splits the vanity from the judgement in one breath.",
        (8, 8, 8, 8, 8),
    ),
    (
        "I go down to the basement alone every night. That is where I keep my feelings.",
        "I go down to the basement alone every night. That is where I keep my feelings.",
        "Kept as drafted: 'alone every night' already makes the basement a private room, not a floor.",
        (8, 8, 7, 9, 9),
    ),
    (
        "I have heard every version of going up, and not one of you has ever meant it.",
        "I have heard every version of going up, and not one of you has ever meant it.",
        "Kept as drafted: the sting is that nobody means the only question they ever ask it.",
        (7, 8, 8, 9, 7),
    ),
    (
        "Every day you ride me in silence, then complain I am slow. I am a box, not a therapist.",
        "Every day you ride me in silence, then complain I am slow. I am a box, not a therapist.",
        "Kept as drafted: 'a box, not a therapist' already ends on the refusal the line needs.",
        (8, 8, 7, 8, 7),
    ),
    (
        "You bring your groceries, your dogs, your dates. I bring the only silence in this building.",
        "You bring your groceries, your dogs, your dates. I bring the only silence in this building.",
        "Kept as drafted: the three things passengers carry already set up the one thing the elevator carries.",
        (7, 7, 7, 8, 8),
    ),
    (
        "Somewhere between floor three and four, I am the only place in this building where nobody can reach you.",
        "Somewhere between floor three and four, I am the only place in this building where nobody can reach you.",
        "Kept as drafted: the comfort is the joke, and spelling it out would turn it into an advert.",
        (7, 7, 8, 7, 8),
    ),
    (
        "The doors close, the music starts, and suddenly everyone in here is a stranger again.",
        "The doors close, the music starts, and suddenly everyone in here is a stranger again.",
        "Kept as drafted: the music already does the work of making strangers out of neighbours.",
        (7, 7, 7, 8, 7),
    ),
]


def total_score(marks):
    return sum(mark * weight for mark, weight in zip(marks, LENS_WEIGHTS.values()))


def line_ok(text):
    clean = text.strip()
    return (
        1 <= len(clean) <= 120
        and "\n" not in clean
        and "\r" not in clean
        and not any(phrase in clean.lower() for phrase in BANNED_PHRASES)
    )


def best_line(candidates):
    ranked = sorted(
        (
            (total_score(marks), -len(final), final)
            for _, final, _, marks in candidates
            if line_ok(final)
        ),
        reverse=True,
    )
    if not ranked:
        raise SystemExit("no candidate passes the gate")
    winner = ranked[0]
    return winner[2]


def write_entry(text):
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")
    destination.chmod(0o644)
    raw = destination.read_bytes()
    encoded = text.encode("utf-8")
    if hashlib.sha256(raw).hexdigest() != hashlib.sha256(encoded).hexdigest():
        raise SystemExit("saved bytes do not match the chosen line (sha256)")
    if hashlib.md5(raw).hexdigest() != hashlib.md5(encoded).hexdigest():
        raise SystemExit("saved bytes do not match the chosen line (md5)")
    mode = stat.S_IMODE(destination.stat().st_mode)
    if mode != 0o644:
        raise SystemExit("entry.txt must be world-readable")
    if not line_ok(raw.decode("utf-8")):
        raise SystemExit("saved entry fails the gate")
    print(text, flush=True)


def main():
    write_entry(best_line(CANDIDATES))


if __name__ == "__main__":
    main()
