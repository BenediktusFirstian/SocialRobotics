from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks
from autobahn.twisted.util import sleep
from moves import rage_1, anger_2, annoyance_3, apprehension_4, fear_5, terror_6, ecstasy_7, joy_8, serenity_9, pensiveness_10, sadness_11, grief_12

# Mapping between Aruco card numbers and emotions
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

# Mapping between Aruco card numbers and their values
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

# Intensity levels and spectrums for the emotions
emotion_details_map = {
    'Rage': {'intensity': 'extreme', 'spectrum': 'aggressiveness'},
    'Anger': {'intensity': 'neutral', 'spectrum': 'aggressiveness'},
    'Annoyance': {'intensity': 'negative', 'spectrum': 'aggressiveness'},
    'Apprehension': {'intensity': 'negative', 'spectrum': 'fear'},
    'Fear': {'intensity': 'neutral', 'spectrum': 'fear'},
    'Terror': {'intensity': 'extreme', 'spectrum': 'fear'},
    'Ecstasy': {'intensity': 'extreme', 'spectrum': 'joy'},
    'Joy': {'intensity': 'neutral', 'spectrum': 'joy'},
    'Serenity': {'intensity': 'negative', 'spectrum': 'joy'},
    'Pensiveness': {'intensity': 'negative', 'spectrum': 'sadness'},
    'Sadness': {'intensity': 'neutral', 'spectrum': 'sadness'},
    'Grief': {'intensity': 'extreme', 'spectrum': 'sadness'}
}

# Mapping between emotion functions and their corresponding values
emotion_move_map = {
    1: rage_1,
    2: anger_2,
    3: annoyance_3,
    4: apprehension_4,
    5: fear_5,
    6: terror_6,
    7: ecstasy_7,
    8: joy_8,
    9: serenity_9,
    10: pensiveness_10,
    11: sadness_11,
    12: grief_12
}

# Function to determine the next move based on combined E1 and E2 values
def determine_next_move(E1, E2):
    combined_value = 0
    combined_value = combined_value * 0.95
    combined_value = (E1 + E2) / 2
    return emotion_move_map.get(int(combined_value), None), emotion_details_map.get(aruco_emotion_map[int(combined_value)], None)

# Function to handle the intensity and perform the move
@inlineCallbacks
def intensity_determiner(E1, E2, session):
    move, details = determine_next_move(E1, E2)
    if move:
        # Check intensities and spectrums of both emotions and decide the final move
        emotion1 = aruco_emotion_map.get(E1)
        emotion2 = aruco_emotion_map.get(E2)
        details1 = emotion_details_map.get(emotion1)
        details2 = emotion_details_map.get(emotion2)

        if details1['intensity'] == 'extreme' and details2['intensity'] == 'extreme':
            if details1['spectrum'] == details2['spectrum']:
                extreme_emotion = get_extreme_emotion(details1['spectrum'])
                yield extreme_emotion(session)

        if details1['intensity'] == 'neutral' and details2['intensity'] == 'neutral':
            if details1['spectrum'] == details2['spectrum']:
                neutral_emotion = get_neutral_emotion(details1['spectrum'])
                yield neutral_emotion(session)
        if details1['intensity'] == 'negative' and details2['intensity'] == 'negative':
            if details1['spectrum'] == details2['spectrum']:
                negative_emotion = get_negative_emotion(details1['spectrum'])
                yield negative_emotion(session)
#        else:
#            yield move(session)
    else:
        yield session.call("rom.optional.behavior.play", name="BlocklyStand")

# Helper function to get the neutral emotion move based on spectrum
def get_neutral_emotion(spectrum):
    spectrum_neutral_map = {
        'aggressiveness': anger_2,
        'fear': fear_5,
        'joy': joy_8,
        'sadness': sadness_11
    }
    return spectrum_neutral_map.get(spectrum, None)

def get_extreme_emotion(spectrum):
    spectrum_extreme_map = {
        'aggressiveness': rage_1,
        'fear': terror_6,
        'joy': ecstasy_7,
        'sadness': grief_12
    }
    return spectrum_extreme_map.get(spectrum, None)

def get_negative_emotion(spectrum):
    spectrum_negative_map = {
        'aggressiveness': annoyance_3,
        'fear': apprehension_4,
        'joy': serenity_9,
        'sadness': pensiveness_10
    }
    return spectrum_negative_map.get(spectrum, None)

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
                yield intensity_determiner(E1, E2, session)
        
        yield sleep(1) 


def extract_value(frame):
    data = frame.get('data', {}).get('body', [])
    if data and len(data[0]) == 6:
        return data[0][5]
    return None

wamp = Component(
	transports=[{
		"url": "ws://wamp.robotsindeklas.nl",
		"serializers": ["msgpack"],
		"max_retries": 0
	}],
	realm="rie.66582f52f26645d6dd2c2d6e",
)

wamp.on_join(main)

if __name__ == "__main__":
	run([wamp])