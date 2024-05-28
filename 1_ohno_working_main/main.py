from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks
from autobahn.twisted.util import sleep
from moves import rage_1, anger_2, annoyance_3, apprehension_4, fear_5, terror_6, ecstasy_7, joy_8, serenity_9, pensiveness_10, sadness_11, grief_12

# Define a mapping between Aruco card numbers and emotions
aruco_emotion_map = {
    1: 'Rage',
    2: 'Anger',
    3: 'Annoyance',
    4: 'Apprehension',
    5: 'Fear',
    6: 'Terror',
    7: 'Ecstasy',
    8: 'Joy',
    9: 'Serenity',
    10: 'Pensiveness',
    11: 'Sadness',
    12: 'Grief'
}

# Define a mapping between Aruco card numbers and their values
emotion_value_map = {
    1: 1,
    2: 2,
    3: 3,
    4: 4,
    5: 5,
    6: 6,
    7: 7,
    8: 8,
    9: 9,
    10: 10,
    11: 11,
    12: 12
}

# Function to determine the next move based on combined E1 and E2 values
@inlineCallbacks
def determine_next_move(E1, E2, session):
    combined_value = (E1 + E2) / 2

    if combined_value == 1:
        yield rage_1(session)
    elif combined_value == 2:
        yield anger_2(session)
    elif combined_value == 3:
        yield annoyance_3(session)
    elif combined_value == 4:
        yield apprehension_4(session)
    elif combined_value == 5:
        yield fear_5(session)
    elif combined_value == 6:
        terror_6(session)
    elif combined_value == 7:
        yield ecstasy_7(session)
    elif combined_value == 8:
        yield joy_8(session)
    elif combined_value == 9:
        yield serenity_9(session)
    elif combined_value == 10:
        yield pensiveness_10(session)
    elif combined_value == 11:
        yield sadness_11(session)
    elif combined_value == 12:
        yield grief_12(session)

    else:
        yield session.call("rom.optional.behavior.play", name="BlocklyStand")

# Function to update E1 and E2 based on the detected Aruco card
def update_emotions(E1, E2, detected_card_number):
    new_value = emotion_value_map.get(detected_card_number, 0)
    if E1 is None and E2 is None:
        E1 = new_value
        E2 = new_value
    else:
        E1 = (E1 + new_value) // 2
        E2 = (E2 + new_value) // 2
    return E1, E2

# Main function to handle the detected Aruco card
@inlineCallbacks
def main(session, details):
    E1, E2 = None, None

    while True:
        yield session.call("rom.optional.behavior.play", name="BlocklyStand")

        # Read the card data
        yield session.call("rie.dialogue.say", text="show me a card")
        frames = yield session.call("rie.vision.card.read")
        if frames:
            frame = frames[0]
            detected_card_number = extract_value(frame)
            if detected_card_number is not None:
                E1, E2 = update_emotions(E1, E2, detected_card_number)
                yield determine_next_move(E1, E2, session)
        
        yield sleep(1)  # Adjust the sleep duration as needed

# Extract value from frame (example implementation)
def extract_value(frame):
    data = frame.get('data', {}).get('body', [])
    if data and len(data[0]) == 6:
        return data[0][5]
    return None

# WAMP component setup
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
