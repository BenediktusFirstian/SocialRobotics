from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks

@inlineCallbacks
def main(session, details):
	yield session.call("rom.optional.behavior.play", name="BlocklyStand")
	# gesture for suprised
	yield session.call("rom.actuator.motor.write",
		frames=[{"time": 400, "data": {"body.arms.left.upper.pitch": 0.0, "body.arms.right.upper.pitch": 0.0}},
			{"time": 800, "data": {"body.arms.left.upper.pitch": -2.60, "body.arms.right.upper.pitch": -2.60}},
			{"time": 1200, "data": {"body.arms.left.upper.pitch": -2.60, "body.arms.right.upper.pitch": -2.60}},
			],
		force=True
	)
	session.leave() # Close the connection with the robot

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