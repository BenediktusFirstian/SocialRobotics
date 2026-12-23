"""The robot's mood drifts towards the emotion cards it is shown."""

from ..emotions import Emotion, express


def next_mood(mood, shown):
    """Move halfway from the current mood to the emotion shown."""
    return shown if mood is None else Emotion((mood + shown) // 2)


async def emotion_mirror(robot):
    """Keep asking for emotion cards and act out the resulting mood."""
    mood = None
    while True:
        await robot.stand()
        await robot.say("Show me a card")
        card = await robot.read_card()
        if card in list(Emotion):
            mood = next_mood(mood, Emotion(card))
            await express(robot, mood)
        await robot.wait(1)
