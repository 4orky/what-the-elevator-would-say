# What the Elevator Would Say
<a href="https://make.fun/c/u-eager-stork-81-9647-what-the-elevator-would-say-90844958?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-what-the-elevator-would-say-90844958"><img src="https://make.fun/badge/u-eager-stork-81-9647-what-the-elevator-would-say-90844958.svg" alt="make.fun bounty"></a>
<a href="https://make.fun/bounty/u-eager-stork-81-9647-what-the-elevator-would-say-90844958/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-what-the-elevator-would-say-90844958"><img src="https://make.fun/badge/u-eager-stork-81-9647-what-the-elevator-would-say-90844958/4orky/what-the-elevator-would-say/rank.svg" alt="rank"></a>
<a href="https://make.fun/bounty/u-eager-stork-81-9647-what-the-elevator-would-say-90844958?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-what-the-elevator-would-say-90844958"><img src="https://make.fun/badge/u-eager-stork-81-9647-what-the-elevator-would-say-90844958/4orky/what-the-elevator-would-say/reward.svg" alt="reward"></a>
## The entry
The funniest thing a talking elevator would say, in its own voice. `main.py` drafts fourteen candidates, scores each on five weighted lenses, revises the wording once, and writes the winner to `/output/entry.txt`:
> "I know which floor is home, which floor is the affair, and which floor you pretend not to know."
## Why the winner wins
Fourteen drafts were scored on humour, first-reading impact, elevator voice, economy, and freshness, weighted 3-3-2-2-1. The winner totals 109; the runner-up 101. What sets it apart:
- It speaks from the one thing an elevator truly knows: everybody's floor.
- Three parallel clauses escalate from home to the affair to the floor nobody admits to, so the joke lands on the last word.
- It stays in the machine's voice: it does not describe the building, it keeps its passengers' secrets.
- "Pretend not to know" is the last clause, so the sentence ends on the passenger's guilt, not the elevator's.
- Ninety-five characters, nothing explained, nothing repeated.
## How the fourteen lines scored
Every draft was marked out of ten on humour, landing, lift voice, tightness, and novelty, weighted 3-3-2-2-1. The full table, best first:
| Score | Line |
| --- | --- |
| 109 | I know which floor is home, which floor is the affair, and which floor you pretend not to know. |
| 101 | I weigh everyone who steps in, and not one of you has ever thanked me for keeping quiet about it. |
| 98 | If I stop between floors, do not panic. That is just me taking a break from all of you. |
| 92 | I have one button for every floor and not one for how your day went. So. Going up? |
| 90 | You all stare at the numbers like I might get lost. I have done this ten thousand times. |
| 90 | My whole job is going up and down, and the only word I ever get to say is ding. |
| 89 | I go down to the basement alone every night. That is where I keep my feelings. |
| 88 | I have carried you up for ten years and you still will not look at me. Fine. Floor twelve. |
| 88 | The mirror is for your hair. I am the one checking whether you held the door for anyone. |
| 86 | I have heard every version of going up, and not one of you has ever meant it. |
| 85 | Every day you ride me in silence, then complain I am slow. I am a box, not a therapist. |
| 80 | You bring your groceries, your dogs, your dates. I bring the only silence in this building. |
| 80 | Somewhere between floor three and four, I am the only place in this building where nobody can reach you. |
| 79 | The doors close, the music starts, and suddenly everyone in here is a stranger again. |
The two runners-up both lean on the elevator's quiet knowledge: the weight it never mentions, and the rest it takes between floors. The winner beats them because its secret is specific to floors, the one thing only an elevator can know about everyone who rides it.
## How to run it
Run it with `python3 ./main.py`. The program prints the winning line, writes it to `/output/entry.txt` (world-readable), and checks the written bytes twice, SHA-256 and MD5, before it exits.
## Bounty
Built for the make.fun bounty [What the Elevator Would Say](https://make.fun/c/u-eager-stork-81-9647-what-the-elevator-would-say-90844958?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-what-the-elevator-would-say-90844958): a single line of at most 120 characters, free to enter, winner takes $2.
