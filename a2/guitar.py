from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks
from autobahn.twisted.util import sleep

@inlineCallbacks
def main(session, details):
    yield session.call("rom.optional.behavior.play", name = "BlocklyStand")
    yield sleep(5)
    # Introduction
    yield session.call("rie.dialogue.say", text="I am going to take a slow, gentle step back.")
    yield sleep(2)

    # Step 1: Shift weight to the left leg gently
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": -0.2, "body.legs.left.upper.pitch": 0.2}}
    ])
    yield sleep(1)

    # Step 2: Lift right leg slightly more
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": -0.5, "body.legs.right.lower.pitch": 0.3}}
    ])
    yield sleep(1)

    # Step 3: Move right leg back in small increments
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.yaw": -0.2}},
        {"time": 1000, "data": {"body.legs.right.upper.yaw": -0.4}},
        {"time": 2000, "data": {"body.legs.right.upper.yaw": -0.6}}
    ])
    yield sleep(3)

    # Step 4: Place right leg down gently
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": 0.0, "body.legs.right.lower.pitch": 0.0, "body.legs.right.upper.yaw": -0.6}}
    ])
    yield sleep(1)

    # Step 5: Adjust foot roll for stability
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.foot.roll": -0.1}},
        {"time": 1000, "data": {"body.legs.right.foot.roll": 0.0}}
    ])
    yield sleep(2)

    # Step 6: Shift weight back to center slowly
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.2}}
    ])
    yield sleep(1)

    # End of the routine
    yield session.call("rie.dialogue.say", text="I have taken a slow and gentle step back.")
    yield session.leave()  # Close the connection with the robot

wamp = Component(
	transports=[{
		"url": "ws://wamp.robotsindeklas.nl",
		"serializers": ["msgpack"],
		"max_retries": 0
	}],
	realm="rie.66431e76c887f6d074f07cc9",
)

wamp.on_join(main)

if __name__ == "__main__":
	run([wamp])