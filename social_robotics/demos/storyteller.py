"""A story with a full-body surrender, followed by touch, card and face sensing."""

from .. import motions

HEAD_SENSORS = ("body.head.front", "body.head.middle", "body.head.rear")


async def storyteller(robot):
    """Act out a story, then react to touch, a card and a face."""
    await robot.stand()
    await robot.wait(1)
    await robot.say("One day a man approached me and said: give me all of your money")
    await robot.say("So I surrendered")
    await surrender(robot)

    await robot.stand()
    await react_to_touch(robot)
    await read_out_card(robot)
    await greet_face(robot)
    await robot.play("BlocklyWaveRightArm")


async def surrender(robot):
    """Raise both hands while taking a careful step backwards."""
    for motion, pause in (
        (motions.SHIFT_WEIGHT_LEFT, 2),
        (motions.LIFT_RIGHT_LEG, 2),
        (motions.HANDS_UP, 2),
        (motions.SWING_RIGHT_LEG_BACK, 3),
        (motions.LOWER_RIGHT_LEG, 2),
        (motions.LEVEL_RIGHT_FOOT, 2),
        (motions.SHIFT_WEIGHT_CENTER, 2),
    ):
        await robot.move(motion)
        await robot.wait(pause)


async def react_to_touch(robot):
    async def on_touch(frame):
        if any(frame["data"].get(sensor) for sensor in HEAD_SENSORS):
            await robot.say("Head is touched!")

    await robot.say("Touch my head!")
    await robot.listen("rom.sensor.touch.stream", on_touch)


async def read_out_card(robot):
    await robot.say("Show me the card")
    number = await robot.read_card()
    if number is not None:
        await robot.say(str(number))


async def greet_face(robot):
    await robot.say("Show me your face")
    await robot.call("rie.vision.face.find")
    await robot.say("Hello, I see you!")
    await robot.call("rie.vision.face.track")
    await robot.say("Thanks for listening!")
