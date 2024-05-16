from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks\

def on_card(frame):
    # This function is called every time the robot sees a card
    print(frame)
	
@inlineCallbacks
def main(session, details):
    # Wait until we see a card
    print("beforelooking")
    frames = yield session.call("rie.vision.card.read")
    print("looking")
    print(frames[0])
    # Here we subscribe to the card data and start a stream
    yield session.subscribe(on_card, "rie.vision.card.stream")
    yield session.call("rie.vision.card.stream")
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