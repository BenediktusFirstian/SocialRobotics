from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks

@inlineCallbacks
def main(session, details):
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    
    yield session.call("rom.actuator.motor.write",
        frames=[
            # Slow, slight head tilt and slight arm movements to indicate sadness
            {"time": 0, "data": {"body.head.pitch": 0.1, "body.head.yaw": 0, "body.arms.right.upper.pitch": 0.5, "body.arms.left.upper.pitch": 0.5, "body.legs.left.upper.pitch": 0, "body.legs.right.upper.pitch": 0}},
            {"time": 2000, "data": {"body.head.pitch": 0.15, "body.head.yaw": 0, "body.arms.right.upper.pitch": 0.4, "body.arms.left.upper.pitch": 0.4, "body.legs.left.upper.pitch": -0.05, "body.legs.right.upper.pitch": -0.05}},
            {"time": 2200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": 0.3, "body.arms.left.upper.pitch": 0.3, "body.legs.left.upper.pitch": -0.1, "body.legs.right.upper.pitch": -0.1}},
            {"time": 4200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.15, "body.legs.right.upper.pitch": -0.15}},
            {"time": 6200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.2, "body.legs.right.upper.pitch": -0.2}},
            {"time": 8200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.2, "body.legs.right.upper.pitch": -0.2}},
            {"time": 10200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.2, "body.legs.right.upper.pitch": -0.2}},
            {"time": 12200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.2, "body.legs.right.upper.pitch": -0.2}},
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
