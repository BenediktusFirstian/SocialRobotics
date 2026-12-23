# Social Robotics

Interactive demos for a humanoid classroom robot. It acts out twelve emotions, tells stories with its whole body, and teaches Dutch and English through speech and ArUco cards.

The robot is controlled in Python over [WAMP](https://wamp-proto.org/), through the [Robots in de Klas](https://robotsindeklas.nl) platform.

## Demos

| Demo | What the robot does | Uses |
| --- | --- | --- |
| `dutch-tutor` | Teaches Dutch numbers and emotions, then tests you on them | Cards, speech, motion |
| `emotion-mirror` | Has a mood that drifts towards each emotion card you show it | Cards, motion |
| `storyteller` | Acts out a story by surrendering and stepping back, then responds to touch, a card and your face | Motion, touch, camera |
| `gestures` | Tells a story that explains nodding and shaking your head | Motion, speech |
| `english-quiz` | Asks spoken English questions and reacts to your answers | Speech recognition |

## Getting started

You need Python 3.10 or newer, and access to a robot on the Robots in de Klas platform.

```bash
git clone https://github.com/BenediktusFirstian/SocialRobotics.git
cd SocialRobotics
pip install -e .
```

Each robot session has its own realm, which looks like `rie.0123abcd...`. Pass the current one when you start a demo:

```bash
python -m social_robotics dutch-tutor --realm rie.YOUR_REALM
```

You can also set it once in the `ROBOT_REALM` environment variable. Press Ctrl+C to stop a demo.

## Emotions

The emotions follow Plutchik's wheel: four families, each at three intensities. Every emotion is a hand-made keyframe animation. The number is its card in `emotion-mirror`.

| Family | Mild | Medium | Intense |
| --- | --- | --- | --- |
| Anger | 3 Annoyance | 2 Anger | 1 Rage |
| Fear | 4 Apprehension | 5 Fear | 6 Terror |
| Joy | 9 Serenity | 8 Joy | 7 Ecstasy |
| Sadness | 10 Pensiveness | 11 Sadness | 12 Grief |

In `emotion-mirror`, each card moves the robot's mood halfway from its current number to the number shown. If it feels grief (12) and sees anger (2), it lands on ecstasy (7).

## Dutch tutor cards

Show a card to choose a lesson:

| Card | Lesson |
| --- | --- |
| 1 | Learn a number from one to ten |
| 2 | Number quiz |
| 3 | Learn four emotions, then take a five-question exam |
| 5 | Stop |

In the emotions exam, card 1 means sad, 2 happy, 3 scared and 4 angry.

## Project structure

```text
social_robotics/
  robot.py       Connection, and wrappers for speech, motion and sensors
  motions.py     Keyframe animations
  emotions.py    The twelve emotions and how they are acted out
  demos/         One file per demo
tests/           Tests that run against a simulated robot
```

## Development

The tests don't need a robot:

```bash
pip install -e ".[dev]"
pytest
ruff check .
```

## Authors

Made in 2024 by [BenediktusFirstian](https://github.com/BenediktusFirstian) and [kaaaveh](https://github.com/kaaaveh).

## License

[MIT](LICENSE)
