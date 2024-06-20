from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks
from autobahn.twisted.util import sleep
from moves import rage_1, anger_2, annoyance_3, apprehension_4, fear_5, terror_6, ecstasy_7, joy_8, serenity_9, pensiveness_10, sadness_11, grief_12

number_mapping = {
    1: {"en": "one", "nl" : "een", "num" : "1"},
    2: {"en": "two", "nl" : "twee", "num": "2"},
    3: {"en": "three", "nl" : "drie", "num" : "3"},
    4: {"en": "four", "nl" : "vier", "num" : "4"},
    5: {"en": "five", "nl" : "vijf", "num" : "5"},
    6: {"en": "six", "nl" : "zes", "num" : "6"},
    7: {"en": "seven", "nl" : "zeven", "num" : "7"},
    8: {"en": "eight", "nl" : "acht", "num" : "8"},
    9: {"en": "nine", "nl" : "negen", "num" : "9"},
    10: {"en": "ten", "nl" : "tien", "num" : "10"}
}


def extract_value(frame):
    data = frame.get('data', {}).get('body', [])
    if data and len(data[0]) == 6:
        return data[0][5]
    return None

@inlineCallbacks
def gameMode(session):
    yield session.call("rie.dialogue.say", text="Welcome to the exam mode. I will explain the rules")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="You have to answer questions about numbers")
    yield sleep(1)

@inlineCallbacks
def tutorMode(session):
    yield session.call("rie.dialogue.say", text="Welcome to the tutor mode, I will teach you numbers in Dutch")
    yield sleep(1)


@inlineCallbacks
def game1(session):
    yield tutorMode(session)
    yield session.call("rie.dialogue.say", text="show me the number you want to learn")
    yield sleep(2)
    frames3 = yield session.call("rie.vision.card.read")
    if frames3:
        frame3 = frames3[0]
        number = extract_value(frame3)
        english_number = number_mapping[number]["en"]
        dutch_number = number_mapping[number]["nl"]
        text = f"{english_number} is called {number} in Dutch."
        yield session.call("rie.dialogue.say", text=text)
        yield sleep(1)
        question = f"Did you learn the number or should I repeat?"
        answers = {"yes": ["yes", "yeah", "ye"], "yep": ["yap", "yo", "yesir", "sure"]}
        answer = yield session.call("rie.dialogue.ask", question=question, answers=answers)
        if answer == "yes" or answer == "yep":
            yield joy_8(session)
            yield session.call("rie.dialogue.say",text="I'm glad I taught you something new!")
            yield sleep(1)
        else:
            yield anger_2(session)
            yield session.call("rie.dialogue.say",text="I will repeat")
            yield sleep(1)
            yield session.call("rie.dialogue.say", text=text)
        sleep(1)
        yield session.call("rie.dialogue.stop")

@inlineCallbacks
def game2(session):
    yield gameMode(session)
    yield session.call("rie.dialogue.say", text="show me a number")
    yield sleep(2)
    frames2 = yield session.call("rie.vision.card.read")
    yield sleep(2)
    if frames2:
        frame2 = frames2[0]
        number = extract_value(frame2)
        english_number = number_mapping[number]["en"]
        dutch_number = number_mapping[number]["nl"]
        question_text = f"How do you say {english_number} in Dutch?"
        yield sleep(2)
        answers = {str(number): [dutch_number]}
        yield session.call("rie.dialogue.say", text=question_text)
        answer = yield session.call("rie.dialogue.ask", question=question_text, answers=answers)
        if answer == str(number):
            yield ecstasy_7(session)
            yield session.call("rie.dialogue.say", text="you were correct!")
        else:
            yield session.call("rie.dialogue.say", text="game over!")
            yield grief_12(session)
        yield session.call("rie.dialogue.stop")


@inlineCallbacks
def main(session, details):
    while True:
        #yield session.call("rie.dialogue.config.language", lang = "nl")
        yield session.call("rie.dialogue.config.language", lang = "en")
        yield session.call("rom.optional.behavior.play", name="BlocklyStand")
        # Read the card data
        yield session.call("rie.dialogue.say", text="show me a card between 1 and 2")
        frames = yield session.call("rie.vision.card.read")
        print( extract_value(frames[0]))
        if frames:
            frame = frames[0]
            detected_card_number = extract_value(frame)
            if detected_card_number is not None and detected_card_number == 2:      # GAME MODE
                yield game2(session)
            if detected_card_number is not None and detected_card_number == 1:      # TUTOR MODE SMART QUESTIONS: USE THIS
                yield game1(session)
            if detected_card_number is not None and detected_card_number == 5:      
                yield session.call("rie.dialogue.say", text="You want to turn me off!")
                yield sadness_11(session)
                yield sleep(1)
                session.leave()
        elif frames is None:
            yield session.call("rom.optional.behavior.play", name="BlocklyStand")

        yield sleep(1) 


wamp = Component(
	transports=[{
		"url": "ws://wamp.robotsindeklas.nl",
		"serializers": ["msgpack"],
		"max_retries": 0
	}],
	realm="rie.6673e71a755a12a49504e07b",
)

wamp.on_join(main)

if __name__ == "__main__":
	run([wamp])
