# Methods Engineering Talk
## From one failure to Reliability

This presentation is about the duties of a methods Engineer.

# Run order

The code at the bottom right of each screen is slide.click (9.3 = slide 9, third click).
The same codes head every paragraph of the Persian notes (`notes/speaker_notes_fa.pdf`).
The four small bars beside it show which part of the talk you are in.

| Slide | Subject | Minutes |
|---|---|---|
| 1 | Title | 1.5 |
| **2** | **Part 1: The failure** | 0.5 |
| 3 | What does P-101 do? (new) | 2 |
| 4 | Two pumps, 02:10 | 3 |
| 5 | Rewind: 60 days | 9 |
| 6 | Hand-offs | 6 |
| **7** | **Part 2: Its causes** | 0.5 |
| 8 | Apollo RCA | 6 |
| 9 | RealityChart | 8 |
| 10 | Solutions and 5 Whys | 8.5 |
| 11 | When to run an RCA | 3.5 |
| **12** | **Part 3: Protection** | 0.5 |
| 13 | Six failure patterns | 11.5 |
| 14 | From records to curves | 13 |
| 15 | Function and seven questions | 13 |
| 16 | Failure modes | 6 |
| 17 | P-F curve | 11.5 |
| 18 | Decision diagram | 8.5 |
| 19 | Testing the standby | 8.5 |
| 20 | What a calendar cannot see | 5.5 |
| **21** | **Part 4: Our part** | 0.5 |
| 22 | Piper Alpha and Texas City | 2.5 |
| 23 | Four branches and Methods | 5 |
| 24 | RCM and RCA loop | 4 |
| 25 | Replay: an ordinary night | 4.5 |
| 26 | Pledges and measures | 3.5 |
| 27 | Five things to take back (new) | 2.5 |
| 28 | Close | 3 |
| 29 | Appendix | on demand |
| 30 | References and further reading (new) | 1.5 |

Total: about 154 minutes before discussion. These add up the times in the notes; rehearse once.
Session 1 = slides 1-14 (about 74 min). Session 2 = slides 15-30 (about 80 min).

## Commands (PowerShell, in this folder, venv active)

    python render_parallel.py            # all slides, low quality
    python render_parallel.py -q h       # final, high quality
    python render_parallel.py 5 9        # only slides 5 and 9
    .\present.ps1 1                      # present session 1
    .\present.ps1 html                   # one HTML file

## Transitions between slides

Each slide ends with a short fade that plays by itself when you click past its last step.
Going BACK across a slide boundary: press Left twice quickly.
To switch the fade off: `FADE_BETWEEN_SLIDES = False` in `style.py`, then render again.

## Persian notes

Edit `notes/speaker_notes_fa.tex`, then in the `notes` folder run it twice:

    xelatex speaker_notes_fa.tex

Needs the `xepersian` package (on the offline PC, install it before you need it). The font is in `notes/fonts`.
The notes do not update themselves: if you add or remove a click, change the codes in the .tex.

## Before presenting: check these with the people who know

- All pump data, evidence, work orders and seal records are invented for teaching.
- 200 m3/h (slide 15), MTBF 4 years and 2% (slide 19), criticality ranking (slide 15): placeholders.
- The amine loop (slide 3) is simplified: confirm it with the process engineer.
- Can off-specification gas create a safety or environmental consequence? (slides 15, 18)
- Pledges (slide 26) and the warning rule (slide 17): agree with each department first.
- Your name: PRESENTER in s01_title.py.
