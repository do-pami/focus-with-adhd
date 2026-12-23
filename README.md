# How to focus with ADHD: 5 levers that take 1 to 5 minutes

Focus rarely comes from more willpower. It comes from making the start cheaper. Five small levers, sorted by time. None of them needs an app.

- [focus-card.md](focus-card.md): the five levers on one card
- [references.bib](references.bib): the 8 studies behind the guide, in BibTeX
- [focus.py](focus.py): three questions, then a 5-minute timer
- Full guide with FAQ: [How to focus with ADHD](https://dopamindadhd.com/guides/how-to-focus-with-adhd/)

## Pick by situation

| Right now | Use |
| --- | --- |
| I cannot start | Lever 1, then lever 5 |
| Something keeps pulling me away | Lever 2 |
| My head is too full | Lever 3 |
| I am restless or foggy | Lever 4 |

One lever that fits beats a list of twenty tips.

## The levers

| # | Lever | Time | Why, and how solid the evidence is |
| --- | --- | --- | --- |
| 1 | Write the next physical step and tie it to a moment | 1 min | "If-then" plans help people start (Gollwitzer, 1999). Not specific to ADHD. |
| 2 | Put the one winning distraction out of reach | 1 min | Interrupted workers finished faster but with more stress (Mark et al., 2008). Not specific to ADHD. |
| 3 | Write down what you are afraid to forget | 2 min | Adults with ADHD score lower on working memory on average (Alderson et al., 2013). |
| 4 | Move | 3 min | Exercise programs helped attention in children with ADHD (Cerrillo-Urbina et al., 2015). Those lasted weeks: this is a reset, not a dose. |
| 5 | Start a 5-minute timer, with permission to stop | 5 min | Time is harder to feel with ADHD (Barkley, 1997). The five-minute promise is a rule of thumb, not a study. |

## What takes longer

- **Sleep and a regular rhythm**
- **Training a skill**: gains are clearest on the skill itself, with small or no effects on everyday symptoms in blinded trials (Westwood et al., 2023)
- **Care**: if focus problems weigh on your life, an assessment and the treatment, therapy or coaching that follows have the strongest evidence

## What does not help

- Waiting to feel like it
- Juggling several tasks at once
- Blaming yourself for drifting. Noticing and coming back is the skill.

## Run it in a terminal

```sh
python focus.py
```

It asks for your next step, the distraction to move and what to park for later, then starts the timer. Parked items go to a local `parked.md`. Python 3.9 or later, no dependencies.

## About

Written by the [Dopami](https://www.do-pami.com/) team, who make [Dopamind](https://dopamindadhd.com/), an app of short focus games for adults with ADHD. General information, not medical advice. Do you have a lever that fits in five minutes? Open an issue.
