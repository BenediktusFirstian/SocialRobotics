from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks
from autobahn.twisted.util import sleep

@inlineCallbacks
def main(session, details):
    # Shake no (move head side to side)

    yield session.call("rie.dialogue.say", text="Hi, I want to tell you a story today.")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="One day a man approached me and said can you give me all of your money?")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="The only thing I did was")
    yield sleep(1)
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 400, "data": {"body.head.yaw": -0.1}},
        {"time": 800, "data": {"body.head.yaw": 0.1}},
        {"time": 1200, "data": {"body.head.yaw": -0.1}},
        {"time": 1600, "data": {"body.head.yaw": 0.0}}
    ])
    yield session.call("rie.dialogue.say", text="this means no.")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="Then he said I am so sorry")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="Will you accept my apology")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="Then. I nodded my head")
    yield sleep(1)

    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 400, "data": {"body.head.pitch": 0.1}},
        {"time": 1200, "data": {"body.head.pitch": -0.1}},
        {"time": 2000, "data": {"body.head.pitch": 0.1}},
        {"time": 2400, "data": {"body.head.pitch": 0.0}}
    ])
    yield session.call("rie.dialogue.say", text="Nodding your head like this means a yes")


    
    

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