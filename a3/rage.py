from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks

@inlineCallbacks
def main(session, details):
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    
    yield session.call("rom.actuator.motor.write",
        frames=[
            # Slow, slight head tilt and slight arm movements to indicate sadness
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
    
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    session.leave() # Close the connection with the robot

wamp = Component(
    transports=[{
        "url": "ws://wamp.robotsindeklas.nl",
        "serializers": ["msgpack"],
        "max_retries": 0
    }],
    realm="rie.664f04baf26645d6dd2bfb1f",
)

wamp.on_join(main)

if __name__ == "__main__":
    run([wamp])
