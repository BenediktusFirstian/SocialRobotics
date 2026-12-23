"""A short story that teaches what nodding and shaking your head mean."""

from .. import motions


async def gestures(robot):
    """Explain yes and no gestures through a story."""
    await tell(
        robot,
        "Hi, I want to tell you a story today.",
        "One day a man approached me and said: can you give me all of your money?",
        "The only thing I did was",
    )
    await robot.move(motions.SHAKE_HEAD)
    await tell(
        robot,
        "This means no.",
        "Then he said: I am so sorry.",
        "Will you accept my apology?",
        "Then I nodded my head.",
    )
    await robot.move(motions.NOD)
    await robot.say("Nodding your head like this means yes.")


async def tell(robot, *lines):
    for line in lines:
        await robot.say(line)
        await robot.wait(1)
