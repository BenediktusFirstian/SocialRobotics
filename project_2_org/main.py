from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks
from autobahn.twisted.util import sleep
from moves import rage_1, anger_2, annoyance_3, apprehension_4, fear_5, terror_6, ecstasy_7, joy_8, serenity_9, pensiveness_10, sadness_11, grief_12
from game3 import game3

detected_card_number = None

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
    global detected_card_number
    data = frame.get('data', {}).get('body', [])
    # print(detected_card_number)
    if data and len(data[0]) == 6:
        # return data[0][5]
        detected_card_number = data[0][5]
    # yield session.call("rie.vision.card.close")
    # return None

@inlineCallbacks
def gameMode(session):
    yield session.call("rie.dialogue.say", text="Welcome to the exam mode. I will explain the rules", lang = "en")
    yield sleep(1)
    yield session.call("rie.dialogue.say", text="You have to answer questions about numbers", lang = "en")
    yield sleep(1)

@inlineCallbacks
def tutorMode(session):
    yield session.call("rie.dialogue.say", text="Welcome to the tutor mode, I will teach you numbers in Dutch", lang = "en")
    yield sleep(1)


@inlineCallbacks
def game1(session):
    yield tutorMode(session)
    yield session.call("rie.dialogue.say", text="show me the number you want to learn", lang = "en")
    yield sleep(2)
    #frames3 = yield session.call("rie.vision.card.read")
    frames3 = 1
    if frames3:
        #frame3 = frames3[0]
        number = detected_card_number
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
            yield session.call("rie.dialogue.say",text="I'm glad I taught you something new!", lang = "en")
            yield sleep(1)
        else:
            yield anger_2(session)
            yield session.call("rie.dialogue.say",text="I will repeat", lang = "en")
            yield sleep(1)
            yield session.call("rie.dialogue.say", text=text)
        sleep(1)
        yield session.call("rie.dialogue.stop")
    
@inlineCallbacks
def game2(session):
    # yield session.call("rie.vision.card.close")
    #yield gameMode(session)
    yield session.call("rie.dialogue.say", text="show me a number", lang = "en")
    
    # frames2 = yield session.call("rie.vision.card.read", time = 3000)
    # print("frames2 in game 2: " + str(frames2))
    #yield session.call("rie.vision.card.read")
    yield sleep(2)
    frames2 = 1
    if frames2:
        # frame2 = frames2[0]
        # print("frame2: " + str(frame2))
        # number = extract_value(frame2)

        print("number: " + str(detected_card_number)) 
    
        english_number = number_mapping[detected_card_number]["en"]
        dutch_number = number_mapping[detected_card_number]["nl"]
        question_text = f"How do you say {english_number} in Dutch?"
        answers = {str(detected_card_number): [dutch_number]}
        answer = yield session.call("rie.dialogue.ask", question=question_text, answers=answers)
        if answer == str(detected_card_number):
            yield ecstasy_7(session)
            yield session.call("rie.dialogue.say", text="you were correct!", lang = "en")
        else:
            yield session.call("rie.dialogue.say", text="game over!", lang = "en")
            yield grief_12(session)
        return
        yield sleep(2)
        answers = {str(number): [dutch_number]}
        yield session.call("rie.dialogue.say", text=question_text)
        answer = yield session.call("rie.dialogue.ask", question=question_text, answers=answers)
        if answer == str(number):
            yield ecstasy_7(session)
            yield session.call("rie.dialogue.say", text="you were correct!", lang = "en")
        else:
            yield session.call("rie.dialogue.say", text="game over!", lang = "en")
            yield grief_12(session)
        yield session.call("rie.dialogue.stop")


@inlineCallbacks
def main(session, details):
    # yield session.call("rie.vision.card.close")
    while True:
        yield session.call("rie.dialogue.config.language", lang = "nl")
        yield session.call("rom.optional.behavior.play", name="BlocklyStand")
        # Read the card data
        yield session.call("rie.dialogue.say", text="show me a card between one and three", lang = "en")
        # frames = yield session.call("rie.vision.card.read")
        # print( extract_value(frames[0]))
        yield session.subscribe(extract_value, "rie.vision.card.stream")
        yield session.call("rie.vision.card.stream")
        print(detected_card_number)
        frames = 1
        sleep(20)

        if frames:

            # frame = frames[0]
            # print("frame in if: " + str(frame))
            yield session.call("rie.vision.card.stream")
            # detected_card_number = extract_value(frame)
            # yield session.call("rie.vision.card.close")
            sleep(10)

            print("detected card number: " + str(detected_card_number))
            if detected_card_number is not None and detected_card_number == 2:      # GAME MODE
                
                yield game2(session)
                # yield session.call("rie.vision.card.close")
            if detected_card_number is not None and detected_card_number == 1:      # TUTOR MODE SMART QUESTIONS: USE THIS
                # yield session.call("rie.vision.card.close")
                yield game1(session)
            if detected_card_number is not None and detected_card_number == 3:
                yield game3(session)
            if detected_card_number is not None and detected_card_number == 5:      
                yield session.call("rie.dialogue.say", text="You want to turn me off!")
                yield sadness_11(session)
                yield sleep(1)
                #yield session.call("rie.vision.card.close")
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