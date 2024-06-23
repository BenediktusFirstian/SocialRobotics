from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks
from autobahn.twisted.util import sleep
 
@inlineCallbacks
def sad(session):
    yield session.call("rie.dialogue.config.language", lang="en") 
    yield session.call("rie.dialogue.say", text="Number 1")
    yield session.call("rom.actuator.motor.write",
        frames=[
            {"time": 0, "data": {"body.head.pitch": 0.1, "body.head.yaw": 0, "body.arms.right.upper.pitch": 0.5, "body.arms.left.upper.pitch": 0.5, "body.legs.left.upper.pitch": 0, "body.legs.right.upper.pitch": 0}},
            {"time": 2000, "data": {"body.head.pitch": 0.15, "body.head.yaw": 0, "body.arms.right.upper.pitch": 0.4, "body.arms.left.upper.pitch": 0.4, "body.legs.left.upper.pitch": -0.05, "body.legs.right.upper.pitch": -0.05}},
            {"time": 2200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": 0.3, "body.arms.left.upper.pitch": 0.3, "body.legs.left.upper.pitch": -0.1, "body.legs.right.upper.pitch": -0.1}},
            {"time": 4200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.2, "body.legs.right.upper.pitch": -0.2}},
            {"time": 6200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.3, "body.legs.right.upper.pitch": -0.3}},
            {"time": 8200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.4, "body.legs.right.upper.pitch": -0.4}},
            {"time": 10200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.5, "body.legs.right.upper.pitch": -0.5}},
            {"time": 12200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.5, "body.legs.right.upper.pitch": -0.5}},
        ],
        force=True,
        sync=True
    )
    print("Perform sad")
    yield session.call("rie.dialogue.config.language", lang="nl")
    yield session.call("rie.dialogue.say", text="Ik ben verdrietig")

@inlineCallbacks
def happy(session):
    yield session.call("rie.dialogue.config.language", lang="en")
    yield session.call("rie.dialogue.say", text="Number 2")
    yield session.call("rom.actuator.motor.write",
        frames=[
            {"time": 0, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 1.0, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 1.0}},
            {"time": 500, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5}},
            {"time": 1000, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": -0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": -0.5}},
            {"time": 1500, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5}},
            {"time": 2000, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": -0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": -0.5}},
            {"time": 2500, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5}},
            {"time": 3000, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": -0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": -0.5}},
            {"time": 3500, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5}},
        ],
        force=True,
        sync=True
    )
    print("Perform happy")
    yield session.call("rie.dialogue.config.language", lang="nl")
    yield session.call("rie.dialogue.say", text="ik ben blij")

@inlineCallbacks
def scared(session):
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    yield session.call("rie.dialogue.config.language", lang="en")
    yield session.call("rie.dialogue.say", text="Number 3")
    sleep(1)
    
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": -0.15, "body.legs.left.upper.pitch": 0.15}}
    ])

    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": -0.28, "body.legs.right.lower.pitch": 0.28}}
    ])      

    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.yaw": -0.1}},
        {"time": 1000, "data": {"body.legs.right.upper.yaw": -0.2}},
        {"time": 2000, "data": {"body.legs.right.upper.yaw": -0.3}},
        {"time": 3000, "data": {"body.legs.right.upper.yaw": -0.4}},
        {"time": 4000, "data": {"body.legs.right.upper.yaw": -0.5}}
    ])

    yield session.call("rom.actuator.motor.write",
        frames=[
            {"time": 0, "data": {"body.head.pitch": 0.1, "body.head.yaw": 0, "body.arms.right.upper.pitch": 0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 400, "data": {"body.head.pitch": 0.15, "body.head.yaw": 0, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 800, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 1200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 1600, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 2000, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 2400, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 2800, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 3200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
        ],
        force=True,
        sync=True
    )
    print("Performing scared")
    yield session.call("rie.dialogue.config.language", lang="nl")
    yield session.call("rie.dialogue.say", text="Ik ben bang")

@inlineCallbacks
def angry(session):
    yield session.call("rie.dialogue.config.language", lang="en")
    yield session.call("rie.dialogue.say", text="Number 4")
    yield session.call("rom.actuator.motor.write",
        frames=[
            {"time": 0, "data": {"body.head.pitch": 0.1, "body.head.yaw": 0, "body.arms.right.upper.pitch": -2.2, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": -.8}},
            {"time": 300, "data": {"body.head.pitch": 0.15, "body.head.yaw": 0, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 600, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.872, "body.arms.right.upper.pitch": -2.2, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": -.8}},
            {"time": 900, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 1200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.872, "body.arms.right.upper.pitch": -2.2, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": -.8}},
            {"time": 1500, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 1800, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.872, "body.arms.right.upper.pitch": -2.2, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": -.8}},
            {"time": 2100, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 2400, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.872, "body.arms.right.upper.pitch": -2.2, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": -.8}},
            {"time": 2700, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 3000, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.872, "body.arms.right.upper.pitch": -2.2, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": -.8}},
            {"time": 3300, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 3600, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.872, "body.arms.right.upper.pitch": -2.2, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": -.8}}
        ],
        force=True,
        sync=True
    )
    print("Perform angry")
    yield session.call("rie.dialogue.config.language", lang="nl")
    yield session.call("rie.dialogue.say", text="ik ben boos")

@inlineCallbacks
def show_emotions(session):
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    yield sad(session)
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    yield happy(session)
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    yield scared(session)
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    yield angry(session)

def extract_value(frame):
    data = frame.get('data', {}).get('body', [])
    if data and len(data[0]) == 6:
        return data[0][5]
    return None

@inlineCallbacks
def game3(session):
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    yield session.call("rom.optional.behavior.play", name="BlocklyWaveRightArm")
    yield session.call("rie.dialogue.config.language", lang="en")
    yield session.call("rie.dialogue.say", text="Hello, lets learn emotions in dutch!")
    yield session.call("rie.dialogue.say", text="Pay attention to the emotion I am going to show and its corresponding number")
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    
    # Show emotions
    while True:
        yield show_emotions(session)
        yield session.call("rie.dialogue.config.language", lang="en")

        question = f"Did you learn all the emotions or should I repeat?"
        answers = {"yes": ["yes", "yeah", "ye"], "yep": ["yap", "yo", "yesir", "sure"]}
        answer = yield session.call("rie.dialogue.ask", question=question, answers=answers)
        if answer == "yes" or answer == "yep":
            yield session.call("rie.dialogue.say",text="We now begin with the exam mode!")
            break
        else:
            yield session.call("rom.optional.behavior.play", name="BlocklyShrug")
            yield session.call("rie.dialogue.say",text="I will now repeat it")
        yield session.call("rie.dialogue.stop")

    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    yield session.call("rie.dialogue.config.language", lang="en")
    yield session.call("rie.dialogue.say", text="Welcome to the exam mode, get ready to show me the aruco cards")

    # Simple question Sad
    while True:
        yield session.call("rie.dialogue.config.language", lang="en")
        yield session.call("rie.dialogue.say", text="Show me the card which means, I am sad")

        # Read the card data
        frames = yield session.call("rie.vision.card.read")
        if frames:
            frame = frames[0]

            value = extract_value(frame)
            if value == 1:
                yield session.call("rom.optional.behavior.play", name="BlocklyApplause")
                yield session.call("rie.dialogue.say", text="Correct! You learnt how to say, I am sad")
                yield session.call("rie.dialogue.config.language", lang="nl")
                yield session.call("rie.dialogue.say", text="Ik ben verdrietig")
                break
            else:
                yield session.call("rom.optional.behavior.play", name="BlocklyShrug")
                yield session.call("rie.dialogue.config.language", lang="en")
                yield session.call("rie.dialogue.say", text="Thats not correct, lets try that again, pay attention closely")
                frame = None
                frames = None

    # Simple question Scared
    while True:
        yield session.call("rie.dialogue.config.language", lang="en")
        yield session.call("rie.dialogue.say", text="Show me the card which means, I am scared")

        # Read the card data
        frames = yield session.call("rie.vision.card.read")
        if frames:
            frame = frames[0]

            value = extract_value(frame)
            if value == 3:
                yield session.call("rom.optional.behavior.play", name="BlocklyApplause")
                yield session.call("rie.dialogue.say", text="Correct! You learnt how to say, I am scared")
                yield session.call("rie.dialogue.config.language", lang="nl")
                yield session.call("rie.dialogue.say", text="Ik ben bang")
                break
            else:
                yield session.call("rom.optional.behavior.play", name="BlocklyShrug")
                yield session.call("rie.dialogue.config.language", lang="en")
                yield session.call("rie.dialogue.say", text="Thats not correct, lets try that again")
                frame = None
                frames = None

    # Complex question Happy
    while True:
        yield session.call("rie.dialogue.config.language", lang="en")
        yield session.call("rie.dialogue.say", text="You received a surprise birthday gift from your best friend. What emotion would you feel?")

        # Read the card data
        frames = yield session.call("rie.vision.card.read")
        if frames:
            frame = frames[0]

            value = extract_value(frame)
            if value == 2:
                yield session.call("rom.optional.behavior.play", name="BlocklyApplause")
                yield session.call("rie.dialogue.say", text="Correct! You would feel Happy")
                yield session.call("rie.dialogue.config.language", lang="nl")
                yield session.call("rie.dialogue.say", text="Ik ben blij")
                break
            else:
                yield session.call("rom.optional.behavior.play", name="BlocklyShrug")
                yield session.call("rie.dialogue.config.language", lang="en")
                yield session.call("rie.dialogue.say", text="Thats not correct, lets try that again")
                frame = None
                frames = None

    # Complex question Sad
    while True:
        yield session.call("rie.dialogue.config.language", lang="en")
        yield session.call("rie.dialogue.say", text="You see a friend at school who is sitting alone and crying. How do you think your friend feels?")

        # Read the card data
        frames = yield session.call("rie.vision.card.read")
        if frames:
            frame = frames[0]

            value = extract_value(frame)
            if value == 1:
                yield session.call("rom.optional.behavior.play", name="BlocklyApplause")
                yield session.call("rie.dialogue.say", text="Correct! You would feel sad")
                yield session.call("rie.dialogue.config.language", lang="nl")
                yield session.call("rie.dialogue.say", text="Ik ben verdrietig")
                break
            else:
                yield session.call("rom.optional.behavior.play", name="BlocklyShrug")
                yield session.call("rie.dialogue.config.language", lang="en")
                yield session.call("rie.dialogue.say", text="Thats not correct, lets try that again")
                frame = None
                frames = None

    # Complex question Angry
    while True:
        yield session.call("rie.dialogue.config.language", lang="en")
        yield session.call("rie.dialogue.say", text="Your sibling breaks your favorite toy. How do you feel?")

        # Read the card data
        frames = yield session.call("rie.vision.card.read")
        if frames:
            frame = frames[0]

            value = extract_value(frame)
            if value == 4:
                yield session.call("rom.optional.behavior.play", name="BlocklyApplause")
                yield session.call("rie.dialogue.say", text="Correct! You would feel angry")
                yield session.call("rie.dialogue.config.language", lang="nl")
                yield session.call("rie.dialogue.say", text="Ik ben boos")
                break
            else:
                yield session.call("rom.optional.behavior.play", name="BlocklyShrug")
                yield session.call("rie.dialogue.config.language", lang="en")
                yield session.call("rie.dialogue.say", text="Thats not correct, lets try that again")
                frame = None
                frames = None

    yield session.call("rie.dialogue.config.language", lang="en")
    yield session.call("rie.dialogue.say", text="Phew, all done! I am happy, Remember! in Dutch it is")
    yield session.call("rie.dialogue.config.language", lang="nl")
    yield session.call("rie.dialogue.say", text="Ik ben blij")

    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    yield session.call("rie.dialogue.config.language", lang="en")
    yield session.call("rie.dialogue.say", text="You now learnt emotions in dutch! Thanks for Playing")
    yield session.call("rom.optional.behavior.play", name="BlocklyWaveRightArm")

    session.leave()  # Close the connection with the robot

@inlineCallbacks
def main(session, details):
    yield session.call("rom.optional.behavior.play", name="BlocklyWaveRightArm")
    game3(session)

wamp = Component(
	transports=[{
		"url": "ws://wamp.robotsindeklas.nl",
		"serializers": ["msgpack"],
		"max_retries": 0
	}],
	realm="rie.6673e71a755a12a49504e07b",
)

wamp.on_join(main)

if __name__ == "__main__":
	run([wamp])
