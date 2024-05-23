from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks
from autobahn.twisted.util import sleep

@inlineCallbacks
def main(session, details):
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    # Move the arms up
    yield session.call("rom.actuator.motor.write",
        frames=[
            {"time": 0, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.left.upper.pitch": -2.3, "body.head.pitch": -0.175}},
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
