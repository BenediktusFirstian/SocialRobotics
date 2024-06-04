from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks
from autobahn.twisted.util import sleep
 
@inlineCallbacks
def sad(session):
    yield session.call("rom.actuator.motor.write",
        frames=[
            # Slow, slight head tilt and slight arm movements to indicate sadness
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

@inlineCallbacks
def happy(session):
    yield session.call("rom.actuator.motor.write",
        frames=[
            {"time": 0, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 1.0, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 1.0}},
            {"time": 400, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5}},
            {"time": 800, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": -0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": -0.5}},
            {"time": 1200, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5}},
            {"time": 1600, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": -0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": -0.5}},
            {"time": 2000, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5}},
            {"time": 2400, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": -0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": -0.5}},
            {"time": 2800, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5}},
        ],
        force=True,
        sync=True
    )
    print("Perform happy")

@inlineCallbacks
def scared(session):
    sleep(2)
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    sleep(2)
    
        # Step 1: Shift weight to the left leg gently
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": -0.15, "body.legs.left.upper.pitch": 0.15}}
    ])
    print("step 1")
    yield sleep(1)

    # Step 2: Lift right leg slightly more
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": -0.28, "body.legs.right.lower.pitch": 0.28}}
    ])
    print("step 2")
    yield sleep(1)              

    # Step 3: Move right leg back in small increments
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.yaw": -0.1}},
        {"time": 1000, "data": {"body.legs.right.upper.yaw": -0.2}},
        {"time": 2000, "data": {"body.legs.right.upper.yaw": -0.3}},
        {"time": 3000, "data": {"body.legs.right.upper.yaw": -0.4}},
        {"time": 4000, "data": {"body.legs.right.upper.yaw": -0.5}}
    ])
    yield sleep(1)

    yield session.call("rom.actuator.motor.write",
        frames=[
            # Slow, slight head tilt and slight arm movements to indicate sadness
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

@inlineCallbacks
def main(session, details):
    session.leave()  # Close the connection with the robot

        
wamp = Component(
	transports=[{
		"url": "ws://wamp.robotsindeklas.nl",
		"serializers": ["msgpack"],
		"max_retries": 0
	}],
	realm="rie.66335d98c887f6d074f02f85",
)

wamp.on_join(main)

if __name__ == "__main__":
	run([wamp])
