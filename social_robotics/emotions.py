"""The robot's twelve emotions: four families at three intensities.

They follow Plutchik's wheel of emotions, and are numbered like the ArUco cards.
"""

from enum import IntEnum

from . import motions


class Emotion(IntEnum):
    RAGE = 1
    ANGER = 2
    ANNOYANCE = 3
    APPREHENSION = 4
    FEAR = 5
    TERROR = 6
    ECSTASY = 7
    JOY = 8
    SERENITY = 9
    PENSIVENESS = 10
    SADNESS = 11
    GRIEF = 12


async def express(robot, emotion):
    """Act out an emotion."""
    if emotion is Emotion.TERROR:
        # Terror is fear, plus a step backwards.
        await robot.stand()
        for step in (
            motions.SHIFT_WEIGHT_LEFT,
            motions.LIFT_RIGHT_LEG,
            motions.SWING_RIGHT_LEG_BACK,
        ):
            await robot.move(step)
            await robot.wait(1)
        frames = motions.FEAR
    else:
        frames = getattr(motions, emotion.name)
    await robot.move(frames, force=True, sync=True)
