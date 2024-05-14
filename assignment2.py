from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks
from autobahn.twisted.util import sleep

@inlineCallbacks
def main(session, details):
    @inlineCallbacks
    def touch(frame):
        if (("body.head.front" in frame["data"] and frame["data"]["body.head.front"]) or
            ("body.head.middle" in frame["data"] and frame["data"]["body.head.middle"]) or
            ("body.head.rear" in frame["data"] and frame["data"]["body.head.rear"])):
                yield session.call("rie.dialogue.say", text="Head is touched!")

    @inlineCallbacks
    def card(frame):
        if frame["data"]:
            card_number = frame["data"]["card_number"]
            yield session.call("rie.dialogue.say", text=f"I see an Aruco card with number {card_number}! Let's dance!")
            yield session.call("rom.optional.behavior.play", name="BlocklyDance")

    @inlineCallbacks
    def face(frame):
        if frame["data"]:
            yield session.call("rie.dialogue.say", text="There is that face! I see you!")
            yield session.call("rom.optional.behavior.play", name="BlocklyWaveRightArm")

    # Initial behavior and dialogue
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    yield session.call("rie.dialogue.say", text="Do you want to hear a story? Touch my head!")
    yield session.subscribe(touch, "rom.sensor.touch.stream")
    yield session.call("rom.sensor.touch.stream")

    # Custom Iconic gesture surprised and nodding
    yield session.call("rie.dialogue.say", text="Hi, I want to tell you a story today.")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="One day a man approached me and said, 'Can you give me all of your money?'")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="The only thing I did was...")
    yield sleep(1)
    yield session.call("rom.actuator.motor.write",
        frames=[
            {"time": 400, "data": {"body.arms.left.upper.pitch": 0.0, "body.arms.right.upper.pitch": 0.0}},
            {"time": 800, "data": {"body.arms.left.upper.pitch": -2.60, "body.arms.right.upper.pitch": -2.60}},
            {"time": 1200, "data": {"body.arms.left.upper.pitch": -2.60, "body.arms.right.upper.pitch": -2.60}}
        ],
        force=True
    )
    yield session.call("rie.dialogue.say", text="This means I surrender")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="Then he said, 'I am so sorry. Will you accept my apology?'")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="Then, I nodded my head")
    yield sleep(1)
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 400, "data": {"body.head.pitch": 0.1}},
        {"time": 1200, "data": {"body.head.pitch": -0.1}},
        {"time": 2000, "data": {"body.head.pitch": 0.1}},
        {"time": 2400, "data": {"body.head.pitch": 0.0}}
    ])
    yield session.call("rie.dialogue.say", text="Nodding your head like this means a yes")

    # Integrate Aruco Card Interaction into the Story
    yield session.call("rie.dialogue.say", text="But then, I saw an Aruco card on the ground.")
    yield session.subscribe(card, "rie.vision.card.stream")
    yield session.call("rie.vision.card.stream")
    yield sleep(5)

    # Face Recognition
    yield session.call("rie.dialogue.say", text="After that, I looked up and saw a kind face.")
    yield session.subscribe(face, "rie.vision.face.stream")
    yield session.call("rie.vision.face.stream")
    yield session.call("rie.vision.face.find")
    yield session.call("rie.vision.face.track")
    yield session.call("rie.dialogue.say", text="Thanks for listening to my story!")
    yield session.call("rom.optional.behavior.play", name="BlocklyWaveRightArm")
    yield sleep(5)
    session.leave()  # Close the connection with the robot

# Define WAMP component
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
