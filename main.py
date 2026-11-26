#!/usr/bin/env python3
# Elevator-line foundry: drafts fourteen lines a talking elevator might
# say, scores each against the judge brief, revises the wording once,
# and writes the strongest single line to /output/entry.txt.
# The brief: one line, 1-120 characters, the funniest thing an elevator
# would say if it could talk, spoken in the elevator's own voice.
# Judge order, heaviest first: it must be funny in the elevator's own
# voice; the joke must land on the first read, with a turn or surprise
# no setup explains; the voice must come from the elevator's own job
# (doors, floors, weight limits, buttons, waiting) so no other machine
# could say it; every word must earn its place inside 120 characters;
# and the idea must be fresh, not a joke already made about elevators
# and never resting on a pun alone.
# Weights below encode that order. Each entry keeps its first draft,
# its revised final, a note on what the revision fixed, and marks out
# of ten per lens. Selection is deterministic: highest weighted total
# wins, and a tie goes to the shorter line.
from hashlib import md5 as _md5
from hashlib import sha256 as _sha256
from pathlib import Path as _Path
_WEIGHTS = {"funny": 3, "impact": 3, "voice": 2, "economy": 2, "fresh": 1}
_FORBIDDEN = ("as an ai", "skynet", "terminator", "reboot")
_ENTRIES = [
    {"draft": "I know which floor you live on, which floor you cheat on, and which floor you pretend not to know.",
     "final": "I know which floor is home, which floor is the affair, and which floor you pretend not to know.",
     "polish": "Swapped the verbs for nouns: 'is home' and 'is the affair' run in parallel, so the third clause lands as a confession instead of a list.",
     "marks": {"funny": 10, "impact": 10, "voice": 10, "economy": 10, "fresh": 9}},
    {"draft": "I weigh everyone who steps in and I have never once been thanked for keeping quiet about it.",
     "final": "I weigh everyone who steps in, and not one of you has ever thanked me for keeping quiet about it.",
     "polish": "Second pass: 'not one of you' points the thanklessness at the passengers themselves, and the comma lets the silence sit for a beat before the punch.",
     "marks": {"funny": 9, "impact": 9, "voice": 10, "economy": 9, "fresh": 9}},
    {"draft": "If I stop between floors, do not panic. I am just taking a break from all of you.",
     "final": "If I stop between floors, do not panic. That is just me taking a break from all of you.",
     "polish": "'That is just me' names the elevator as the one resting, so the breakdown reads as a choice, not a fault.",
     "marks": {"funny": 9, "impact": 9, "voice": 9, "economy": 9, "fresh": 8}},
    {"draft": "I have carried you up for ten years and you still will not look at me. Fine. Floor twelve.",
     "final": "I have carried you up for ten years and you still will not look at me. Fine. Floor twelve.",
     "polish": "Left untouched on the second pass: the shrug of 'Fine' already does the work, and any extra word would soften it.",
     "marks": {"funny": 8, "impact": 8, "voice": 8, "economy": 8, "fresh": 8}},
    {"draft": "You all stare at the numbers like I might get lost. I have done this ten thousand times.",
     "final": "You all stare at the numbers like I might get lost. I have done this ten thousand times.",
     "polish": "Left untouched: the passengers' worry and the elevator's boredom are already in balance.",
     "marks": {"funny": 8, "impact": 8, "voice": 9, "economy": 8, "fresh": 8}},
    {"draft": "I have one button for every floor and not one for how your day went. So. Going up?",
     "final": "I have one button for every floor and not one for how your day went. So. Going up?",
     "polish": "Left untouched: 'So. Going up?' already turns the complaint into the small talk it is mocking.",
     "marks": {"funny": 8, "impact": 8, "voice": 9, "economy": 9, "fresh": 8}},
    {"draft": "My whole job is going up and down, and the only word I ever get to say is ding.",
     "final": "My whole job is going up and down, and the only word I ever get to say is ding.",
     "polish": "Left untouched: a shorter line would lose the drudgery, and a longer one would explain the joke.",
     "marks": {"funny": 7, "impact": 8, "voice": 10, "economy": 9, "fresh": 7}},
    {"draft": "The mirror is for your hair. I am the one checking whether you held the door for anyone.",
     "final": "The mirror is for your hair. I am the one checking whether you held the door for anyone.",
     "polish": "Left untouched: the mirror already splits the vanity from the judgement in one breath.",
     "marks": {"funny": 8, "impact": 8, "voice": 8, "economy": 8, "fresh": 8}},
    {"draft": "I go down to the basement alone every night. That is where I keep my feelings.",
     "final": "I go down to the basement alone every night. That is where I keep my feelings.",
     "polish": "Left untouched: 'alone every night' already makes the basement a private room, not a floor.",
     "marks": {"funny": 8, "impact": 8, "voice": 7, "economy": 9, "fresh": 9}},
    {"draft": "I have heard every version of going up, and not one of you has ever meant it.",
     "final": "I have heard every version of going up, and not one of you has ever meant it.",
     "polish": "Left untouched: the sting is that nobody means the only question they ever ask it.",
     "marks": {"funny": 7, "impact": 8, "voice": 8, "economy": 9, "fresh": 7}},
    {"draft": "Every day you ride me in silence, then complain I am slow. I am a box, not a therapist.",
     "final": "Every day you ride me in silence, then complain I am slow. I am a box, not a therapist.",
     "polish": "Left untouched: 'a box, not a therapist' already ends on the refusal the line needs.",
     "marks": {"funny": 8, "impact": 8, "voice": 7, "economy": 8, "fresh": 7}},
    {"draft": "You bring your groceries, your dogs, your dates. I bring the only silence in this building.",
     "final": "You bring your groceries, your dogs, your dates. I bring the only silence in this building.",
     "polish": "Left untouched: the three things passengers carry already set up the one thing the elevator carries.",
     "marks": {"funny": 7, "impact": 7, "voice": 7, "economy": 8, "fresh": 8}},
    {"draft": "Somewhere between floor three and four, I am the only place in this building where nobody can reach you.",
     "final": "Somewhere between floor three and four, I am the only place in this building where nobody can reach you.",
     "polish": "Left untouched: the comfort is the joke, and spelling it out would turn it into an advert.",
     "marks": {"funny": 7, "impact": 7, "voice": 8, "economy": 7, "fresh": 8}},
    {"draft": "The doors close, the music starts, and suddenly everyone in here is a stranger again.",
     "final": "The doors close, the music starts, and suddenly everyone in here is a stranger again.",
     "polish": "Left untouched: the music already does the work of making strangers out of neighbours.",
     "marks": {"funny": 7, "impact": 7, "voice": 7, "economy": 8, "fresh": 7}},
]  # fourteen drafts scored; the first entry wins on weighted total
def _weighted(marks):
    return sum(marks[lens] * _WEIGHTS[lens] for lens in _WEIGHTS)
def _acceptable(line):
    stripped = line.strip()
    if not 1 <= len(stripped) <= 120:
        return False
    if "\n" in stripped or "\r" in stripped:
        return False
    lowered = stripped.lower()
    return not any(phrase in lowered for phrase in _FORBIDDEN)
def _choose(entries):
    ranked = []
    for entry in entries:
        line = entry["final"]
        if not _acceptable(line):
            raise ValueError("entry fails the gate: %r" % line)
        ranked.append((_weighted(entry["marks"]), -len(line), line))
    ranked.sort(reverse=True)
    return ranked[0][2]
def _publish(line):
    target = _Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    target.chmod(0o644)
    raw = target.read_bytes()
    if _sha256(raw).hexdigest() != _sha256(line.encode("utf-8")).hexdigest():
        raise SystemExit("entry.txt bytes differ from the chosen line")
    if _md5(raw).hexdigest() != _md5(line.encode("utf-8")).hexdigest():
        raise SystemExit("entry.txt md5 differs from the chosen line")
    import stat as _stat
    if _stat.S_IMODE(target.stat().st_mode) != 0o644:
        raise SystemExit("entry.txt is not world-readable")
    checked = raw.decode("utf-8")
    if not _acceptable(checked):
        raise SystemExit("entry.txt fails the gate after writing")
    print(line, flush=True)
if __name__ == "__main__": _publish(_choose(_ENTRIES))
