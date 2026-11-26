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
## How to run it
Run it with `python3 ./main.py`. The program prints the winning line, writes it to `/output/entry.txt` (world-readable), and checks the written bytes twice, SHA-256 and MD5, before it exits.
## Bounty
Built for the make.fun bounty [What the Elevator Would Say](https://make.fun/c/u-eager-stork-81-9647-what-the-elevator-would-say-90844958?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-what-the-elevator-would-say-90844958): a single line of at most 120 characters, free to enter, winner takes $2.
