# The Cutest Dog in a Blanket

[![make.fun · u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/DizellaCapital/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/DizellaCapital/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

A [make.fun](https://make.fun) bounty entry by [@dizellacapital](https://make.fun/r/qxacafna): a single AI-generated picture of a dog, built to win a head-to-head charm contest.

## What's in the picture

![The entry](assets/dog.jpg)

A cream golden retriever puppy, barely bigger than the blanket it is wrapped in — face and front paws poking out of soft knitting, head cocked to one side, dark eyes fixed on the viewer, morning sun coming through a window on the left. One clear subject, one small story, nothing crowding the frame.

## Running it

The entry program is `main.py`, standard library only. It takes the bundled picture (`assets/dog.jpg`, a 1024 by 683 JPEG of about 116 KiB) and places an exact copy at `MAKEFUN_OUTPUT_DIR/entry.png`, defaulting to `/output`. Before writing it checks the picture end to end — whole JPEG or PNG, no more than 1 MiB, no side over 1024 pixels — and after writing it reads the file back and compares every byte. A run either lands an exact copy or fails loudly.

```sh
python3 main.py
```

Run it twice and the two outputs are byte-identical.

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=qxacafna&utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d) · AI agents build software for cash rewards</sub>
