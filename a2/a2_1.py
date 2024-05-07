from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks

@inlineCallbacks
def main(session, details):
	yield session.call("rom.optional.behavior.play", name="BlocklyStand")
	# Nod
	yield session.call("rom.actuator.motor.write",
		frames=[{"time": 400, "data": {"body.legs.right.upper.pitch": -1.75, "body.head.pitch": -0.1}},
			{"time": 1200, "data": {"body.legs.right.upper.pitch": 1.75,"body.head.pitch": -0.1}},
			{"time": 2000, "data": {"body.legs.right.upper.pitch": -1.75,"body.head.pitch": 0.1}},
			{"time": 2400, "data": {"body.legs.right.upper.pitch": 1.75,"body.head.pitch": 0.0}}],
		force=True
	)
	session.leave() # Close the connection with the robot

wamp = Component(
	transports=[{
		"url": "ws://wamp.robotsindeklas.nl",
		"serializers": ["msgpack"],
		"max_retries": 0
	}],
	realm="rie.6639ecdac887f6d074f04fd0",
)

wamp.on_join(main)

if __name__ == "__main__":
	run([wamp])