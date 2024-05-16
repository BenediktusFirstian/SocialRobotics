from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks
from autobahn.twisted.util import sleep

def extract_value(frame):
    data = frame.get('data', {}).get('body', [])
    if data and len(data[0]) == 6:
        return data[0][5]
    return None

@inlineCallbacks
def main(session, details):
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    yield sleep(1)

    # Introduction
    yield session.call("rie.dialogue.say", text="One day a man approached me and said give me all of your money")
    yield session.call("rie.dialogue.say", text="so I surrondered")

    # Step 1: Shift weight to the left leg gently
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": -0.15, "body.legs.left.upper.pitch": 0.15}}
    ])
    print("step 1")
    yield sleep(2)

    # Step 2: Lift right leg slightly more
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": -0.28, "body.legs.right.lower.pitch": 0.28}}
    ])
    print("step 2")
    yield sleep(2)

    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.arms.left.upper.pitch": 0.0, "body.arms.right.upper.pitch": 0.0}},
        {"time": 400, "data": {"body.arms.left.upper.pitch": -2.50, "body.arms.right.upper.pitch": -2.50}},
        {"time": 800, "data": {"body.arms.left.upper.pitch": -2.50, "body.arms.right.upper.pitch": -2.50}}
        ])
    yield sleep(2)                   

    # Step 3: Move right leg back in small increments
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.yaw": -0.1}},
        {"time": 1000, "data": {"body.legs.right.upper.yaw": -0.2}},
        {"time": 2000, "data": {"body.legs.right.upper.yaw": -0.3}},
        {"time": 3000, "data": {"body.legs.right.upper.yaw": -0.4}},
        {"time": 4000, "data": {"body.legs.right.upper.yaw": -0.5}}
    ])
    print("step 3")
    yield sleep(3)

    # Step 4: Place right leg down gently
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": 0.0, "body.legs.right.lower.pitch": 0.0, "body.legs.right.upper.yaw": -0.2}}
    ])
    print("step 4")
    yield sleep(2)

    # Step 5: Adjust foot roll for stability
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.foot.roll": -0.05}},
        {"time": 1000, "data": {"body.legs.right.foot.roll": 0.0}}
    ])
    print("step 5")
    yield sleep(2)

    # Step 6: Shift weight back to center slowly
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": 0.100, "body.legs.left.upper.pitch": -0.100}}
    ])
    print("step 6")
    yield sleep(2)

    @inlineCallbacks
    def touch(frame):
        if (("body.head.front" in frame["data"] and frame["data"]["body.head.front"]) or
            ("body.head.middle" in frame["data"] and frame["data"]["body.head.middle"]) or
            ("body.head.rear" in frame["data"] and frame["data"]["body.head.rear"])):
                yield session.call("rie.dialogue.say", text="Head is touched!")

    # touching the head
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    yield session.call("rie.dialogue.say", text="Touch my head!")
    yield session.subscribe(touch, "rom.sensor.touch.stream")
    yield session.call("rom.sensor.touch.stream")

    # card
    # Ask the robot to show the card
    yield session.call("rie.dialogue.say", text="show me the card")
    
    # Read the card data
    frames = yield session.call("rie.vision.card.read")
    if frames:
        frame = frames[0]
        print(frame)

        value = extract_value(frame)
        if value is not None:
            print(value)
            

            yield session.call("rie.dialogue.say", text=str(value))

    # face recognition
    yield session.call("rie.dialogue.say", text="Show me your face")
    yield session.call("rie.vision.face.find")
    yield session.call("rie.dialogue.say", text="Hallo i see you!")
    yield session.call("rie.vision.face.track")
    yield session.call("rie.dialogue.say", text="thanks for listening!")
    yield session.call("rom.optional.behavior.play", name="BlocklyWaveRightArm")

    yield session.leave()  # Close the connection with the robot

wamp = Component(
	transports=[{
		"url": "ws://wamp.robotsindeklas.nl",
		"serializers": ["msgpack"],
		"max_retries": 0
	}],
	realm="rie.6645bd69f26645d6dd2bc91c",
)

wamp.on_join(main)

if __name__ == "__main__":
	run([wamp])