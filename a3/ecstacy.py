from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks
from autobahn.twisted.util import sleep

@inlineCallbacks
def main(session, details):
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")

    # yield session.call("rom.actuator.audio.stream",
    #     url="https://audio.jukehost.co.uk/4J9jDCiwnpYRyOGZLeWIjbwmScuvAG59",
    #     sync=False
    # )
    # yield session.call("rom.actuator.audio.stop")   
    
    # happy
    yield session.call("rom.actuator.motor.write",
        frames=[
            {"time": 0, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 1.0, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 1.0, "body.head.pitch": 0.175, "body.head.yaw": 0}},
            {"time": 300, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5, "body.head.pitch": -0.175, "body.head.yaw": 0.2}},
            {"time": 600, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": -0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": -0.5, "body.head.pitch": 0.175, "body.head.yaw": -0.2}},
            {"time": 900, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5, "body.head.pitch": -0.175, "body.head.yaw": 0.2}},
            {"time": 1200, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": -0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": -0.5, "body.head.pitch": 0.175, "body.head.yaw": -0.2}},
            {"time": 1500, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5, "body.head.pitch": -0.175, "body.head.yaw": 0.2}},
            {"time": 1800, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": -0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": -0.5, "body.head.pitch": 0.175, "body.head.yaw": -0.2}},
            {"time": 2100, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5, "body.head.pitch": -0.175, "body.head.yaw": 0.2}},
            {"time": 2400, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": -0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": -0.5, "body.head.pitch": 0.175, "body.head.yaw": -0.2}},
            {"time": 2700, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5, "body.head.pitch": -0.175, "body.head.yaw": 0.2}},
            {"time": 3000, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": -0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": -0.5, "body.head.pitch": 0.175, "body.head.yaw": 0}},
            {"time": 3300, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5, "body.head.pitch": 0.175, "body.head.yaw": 0}},
        ],
        force=True,
        sync=True
    )

    session.leave() # Close the connection with the robot

# Create wamp connection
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
