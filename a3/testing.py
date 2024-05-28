from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks

@inlineCallbacks
def rage_1(session):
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

@inlineCallbacks
def anger_2(session):
        yield session.call("rom.actuator.motor.write",
        frames=[
            # Slow, slight head tilt and slight arm movements to indicate sadness
            {"time": 0, "data": {"body.head.pitch": 0.1, "body.head.yaw": 0, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 400, "data": {"body.head.pitch": 0.15, "body.head.yaw": 0, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 800, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.872, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 1200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 1600, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.872, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 2000, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 2400, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.872, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 2800, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 3200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
        ],
        force=True,
        sync=True
    )

@inlineCallbacks
def annoyance_3(session):
    yield session.call("rom.actuator.motor.write",
        frames=[
            # Slow, slight head tilt and slight arm movements to indicate sadness
            {"time": 0, "data": {"body.head.pitch": 0.1, "body.head.yaw": 0, "body.arms.right.upper.pitch": -1.0, "body.torso.yaw":0.2}},
            {"time": 400, "data": {"body.head.pitch": 0.15, "body.head.yaw": -0.5, "body.arms.right.upper.pitch": -1.5, "body.torso.yaw":0.4}},
            {"time": 800, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.7, "body.arms.right.upper.pitch": -1.75, "body.torso.yaw":0.5}},
            {"time": 1200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.torso.yaw":0.8}},
            {"time": 1600, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.torso.yaw":0.8}},
            {"time": 2000, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.torso.yaw":0.8}},
            {"time": 2400, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.torso.yaw":0.8}},
            {"time": 2800, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.torso.yaw":0.8}},
            {"time": 3200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.872, "body.arms.right.upper.pitch": -2.0, "body.torso.yaw":0.8}},
        ],
        force=True,
        sync=True
    )

@inlineCallbacks
def apprehension_4(session):
    yield session.call("rom.actuator.motor.write",
        frames=[
            # Slow, slight head tilt and slight arm movements to indicate sadness
            {"time": 0, "data": {"body.head.pitch": 0.1, "body.head.yaw": 0, "body.arms.right.upper.pitch": 0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 400, "data": {"body.head.pitch": 0.15, "body.head.yaw": 0, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 800, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 1200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 1600, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 2000, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 2400, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 2800, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
            {"time": 3200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1}},
        ],
        force=True,
        sync=True
    )
    sleep(1)

@inlineCallbacks
def fear_5(session):
        yield session.call("rom.actuator.motor.write",
        frames=[
            # Slow, slight head tilt and slight arm movements to indicate sadness
            {"time": 0, "data": {"body.head.pitch": 0.1, "body.head.yaw": 0, "body.arms.right.upper.pitch": 0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 400, "data": {"body.head.pitch": 0.15, "body.head.yaw": 0, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 800, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 1200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 1600, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 2000, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 2400, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 2800, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 3200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
        ],
        force=True,
        sync=True
    )
        

@inlineCallbacks
def terror_6(session):
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    sleep(2)
    
        # Step 1: Shift weight to the left leg gently
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": -0.15, "body.legs.left.upper.pitch": 0.15}}
    ])
    print("step 1")
    yield sleep(1)

    # Step 2: Lift right leg slightly more
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.pitch": -0.28, "body.legs.right.lower.pitch": 0.28}}
    ])
    print("step 2")
    yield sleep(1)              

    # Step 3: Move right leg back in small increments
    yield session.call("rom.actuator.motor.write", frames=[
        {"time": 0, "data": {"body.legs.right.upper.yaw": -0.1}},
        {"time": 1000, "data": {"body.legs.right.upper.yaw": -0.2}},
        {"time": 2000, "data": {"body.legs.right.upper.yaw": -0.3}},
        {"time": 3000, "data": {"body.legs.right.upper.yaw": -0.4}},
        {"time": 4000, "data": {"body.legs.right.upper.yaw": -0.5}}
    ])
    print("step 3")
    yield sleep(1)

    yield session.call("rom.actuator.motor.write",
        frames=[
            # Slow, slight head tilt and slight arm movements to indicate sadness
            {"time": 0, "data": {"body.head.pitch": 0.1, "body.head.yaw": 0, "body.arms.right.upper.pitch": 0, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 400, "data": {"body.head.pitch": 0.15, "body.head.yaw": 0, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 800, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 1200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 1600, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 2000, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 2400, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 2800, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
            {"time": 3200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": -1.4, "body.arms.right.lower.roll": -1, "body.arms.left.upper.pitch": -2.0, "body.arms.left.lower.roll": -1, "body.torso.yaw": .8}},
        ],
        force=True,
        sync=True
    )

@inlineCallbacks
def ecstasy_7(session):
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

@inlineCallbacks
def joy_8(session):
    yield session.call("rom.actuator.motor.write",
        frames=[
            {"time": 0, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 1.0, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 1.0}},
            {"time": 400, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5}},
            {"time": 800, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": -0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": -0.5}},
            {"time": 1200, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5}},
            {"time": 1600, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": -0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": -0.5}},
            {"time": 2000, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5}},
            {"time": 2400, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": -0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": -0.5}},
            {"time": 2800, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.right.lower.roll": 0.5, "body.arms.left.upper.pitch": -2.3, "body.arms.left.lower.roll": 0.5}},
        ],
        force=True,
        sync=True
    )

@inlineCallbacks
def serenity_9(session):
    yield session.call("rom.actuator.motor.write",
        frames=[
            {"time": 0, "data": {"body.arms.right.upper.pitch": -2.5, "body.arms.left.upper.pitch": -2.3, "body.head.pitch": -0.175}},
        ],
        force=True,
        sync=True
    )

@inlineCallbacks
def pensiveness_10(session):
    yield session.call("rom.actuator.motor.write",
        frames=[
            # Slow, slight head tilt and slight arm movements to indicate sadness
            {"time": 0, "data": {"body.head.pitch": 0.1, "body.head.yaw": 0, "body.arms.right.upper.pitch": 0.5, "body.arms.left.upper.pitch": 0.5}},
            {"time": 2000, "data": {"body.head.pitch": 0.15, "body.head.yaw": 0, "body.arms.right.upper.pitch": 0.05, "body.arms.left.upper.pitch": 0.05}},
            {"time": 2200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": 0.05, "body.arms.left.upper.pitch": 0.05}},
            {"time": 4200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.5, "body.arms.right.upper.pitch": 0.05, "body.arms.left.upper.pitch": 0.05}},
            {"time": 6200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": 0.05, "body.arms.left.upper.pitch": 0.05}},
            {"time": 8200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.5, "body.arms.right.upper.pitch": 0.05, "body.arms.left.upper.pitch": 0.05}},
            {"time": 10200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": 0.05, "body.arms.left.upper.pitch": 0.05}},
            {"time": 12200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.5, "body.arms.right.upper.pitch": 0.05, "body.arms.left.upper.pitch": 0.05}},
        ],
        force=True,
        sync=True
    )

@inlineCallbacks
def sadness_11(session):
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

@inlineCallbacks
def grief_12(session):
    yield session.call("rom.actuator.motor.write",
        frames=[
            # Slow, slight head tilt and slight arm movements to indicate sadness
            {"time": 0, "data": {"body.head.pitch": 0.1, "body.head.yaw": 0, "body.arms.right.upper.pitch": 0.5, "body.arms.left.upper.pitch": 0.5, "body.legs.left.upper.pitch": 0, "body.legs.right.upper.pitch": 0}},
            {"time": 2000, "data": {"body.head.pitch": 0.15, "body.head.yaw": 0, "body.arms.right.upper.pitch": 0.4, "body.arms.left.upper.pitch": 0.4, "body.legs.left.upper.pitch": -0.05, "body.legs.right.upper.pitch": -0.05}},
            {"time": 2200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": 0.3, "body.arms.left.upper.pitch": 0.3, "body.legs.left.upper.pitch": -0.1, "body.legs.right.upper.pitch": -0.1}},
            {"time": 4200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.2, "body.legs.right.upper.pitch": -0.2}},
            {"time": 6200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.3, "body.legs.right.upper.pitch": -0.3}},
            {"time": 8200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.4, "body.legs.right.upper.pitch": -0.4}},
            {"time": 10200, "data": {"body.head.pitch": 0.175, "body.head.yaw": 0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.5, "body.legs.right.upper.pitch": -0.5}},
            {"time": 12200, "data": {"body.head.pitch": 0.175, "body.head.yaw": -0.5, "body.arms.right.upper.pitch": 0.2, "body.arms.left.upper.pitch": 0.2, "body.legs.left.upper.pitch": -0.5, "body.legs.right.upper.pitch": -0.5}},
        ],
        force=True,
        sync=True
    )

def extract_value(frame):
    data = frame.get('data', {}).get('body', [])
    if data and len(data[0]) == 6:
        return data[0][5]
    return None

@inlineCallbacks
def main(session, details):
    value = None
    yield session.call("rom.optional.behavior.play", name="BlocklyStand")

    # Read the card data
    frames = yield session.call("rie.vision.card.read")
    if frames:
        frame = frames[0]

        value = extract_value(frame)
        if value is not None:
            if value == 2:
                yield annoyance_3 (session)
            elif value == 5:
                yield anger_2 (session)
            elif value == 7:
                yield grief_12 (session)
        else:
            yield session.call("rie.dialogue.say", text="Please show me a card!")

    yield session.call("rom.optional.behavior.play", name="BlocklyStand")
    yield session.leave()  # Close the connection with the robot


wamp = Component(
    transports=[{
        "url": "ws://wamp.robotsindeklas.nl",
        "serializers": ["msgpack"],
        "max_retries": 0
    }],
    realm="rie.6655a3aff26645d6dd2c1e97",
)

wamp.on_join(main)

if __name__ == "__main__":
    run([wamp])

