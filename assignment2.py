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
            yield session.call("rie.dialogue.say", text=f"I see an Aruco card with number {card_number}!")
            yield session.call("rom.optional.behavior.play", name="BlocklyDab")

    # Initial behavior and dialogue
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    yield session.call("rie.dialogue.say", text="Do you want to hear a story? Touch my head!")
    yield session.subscribe(touch, "rom.sensor.touch.stream")
    yield session.call("rom.sensor.touch.stream")

    # Start of story
    yield session.call("rie.dialogue.say", text="Hi, I want to tell you a story today.")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="One day a man approached me and said, 'Can you give me all of your money?'")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="The only thing I did was...")
    yield sleep(1)
    # Iconic gesture

    # Step 1: Shift weight to the left leg gently
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": -0.15, "body.legs.left.upper.pitch": 0.15}}
    ])
    print("step 1")
    yield sleep(2)

    # Step 2: Lift right leg slightly more
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": -0.28, "body.legs.right.lower.pitch": 0.28}}
    ])
    print("step 2")
    yield sleep(2)

    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.arms.left.upper.pitch": 0.0, "body.arms.right.upper.pitch": 0.0}},
        {"time": 400, "data": {"body.arms.left.upper.pitch": -2.50, "body.arms.right.upper.pitch": -2.50}},
        {"time": 800, "data": {"body.arms.left.upper.pitch": -2.50, "body.arms.right.upper.pitch": -2.50}}
        ])
    yield sleep(2)                   

    # Step 3: Move right leg back in small increments
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.yaw": -0.1}},
        {"time": 1000, "data": {"body.legs.right.upper.yaw": -0.2}},
        {"time": 2000, "data": {"body.legs.right.upper.yaw": -0.3}},
        {"time": 3000, "data": {"body.legs.right.upper.yaw": -0.4}},
        {"time": 4000, "data": {"body.legs.right.upper.yaw": -0.5}}
    ])
    print("step 3")
    yield sleep(5)

    # Step 4: Place right leg down gently
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": 0.0, "body.legs.right.lower.pitch": 0.0, "body.legs.right.upper.yaw": -0.2}}
    ])
    print("step 4")
    yield sleep(2)

    # Step 5: Adjust foot roll for stability
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.foot.roll": -0.05}},
        {"time": 1000, "data": {"body.legs.right.foot.roll": 0.0}}
    ])
    print("step 5")
    yield sleep(2)

    # Step 6: Shift weight back to center slowly
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": 0.100, "body.legs.left.upper.pitch": -0.100}}
    ])
    print("step 6")
    yield sleep(2)

    yield session.call("rie.dialogue.say", text="This means I surrender")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="Then he said, 'I am so sorry. Will you accept my apology?'")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="Then, I nodded my head")
    yield sleep(1)

    # # Integrate Aruco Card Interaction into the Story
    # yield session.call("rie.dialogue.say", text="But then, I saw an Aruco card on the ground.")
    # yield session.subscribe(card, "rie.vision.card.stream")
    # yield session.call("rie.vision.card.stream")
    # yield sleep(5)

    # Face Recognition
    yield session.call("rie.dialogue.say", text="After that, I looked up and saw a kind face.")
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    yield session.call("rie.vision.face.find")
    yield session.call("rie.dialogue.say", text="Hallo i see you!")
    yield session.call("rie.vision.face.track")
    yield session.call("rie.dialogue.say", text="thanks for listening!")
    yield sleep(5)
    session.leave()  # Close the connection with the robot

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
