from autobahn.twisted.component import Component, run
from twisted.internet.defer import inlineCallbacks
from autobahn.twisted.util import sleep
 
 
@inlineCallbacks
def main(session, details):
    yield handle_first_question(session)
    yield handle_x_question(session)
    yield handle_second_question(session)
    yield handle_third_question(session)
    yield handle_fourth_question(session)
    session.leave()  # Close the connection with the robot
 
 
@inlineCallbacks
def handle_first_question(session):
    global sess
    sess = session
    question = "what is the past tense of go?"
    keywords = ["went", "vent"]
    @inlineCallbacks
    def on_keyword(frame):
        global sess
        c = frame["data"]["body"]["certainty"]
        print("certainty ",c, ": ",frame)
        if ("certainty" in frame["data"]["body"] and
			frame["data"]["body"]["certainty"] > 0.45):
                yield sess.call("rie.dialogue.say_animated",
						text="I agree, the past tense is went!")
                yield sess.call("rom.optional.behavior.play", name="BlocklyHappy")
        else:
             yield sess.call("rie.dialogue.say_animated",
						text="You were wrong!")
    yield session.call("rie.dialogue.config.language", lang="en")
    yield session.call("rie.dialogue.keyword.language", lang="en")
    yield session.call("rie.dialogue.say_animated",
						text=question)
    yield session.call("rie.dialogue.keyword.add",
						keywords=keywords) #["yes", "definitely"])
    yield session.subscribe(on_keyword, "rie.dialogue.keyword.stream")
    yield session.call("rie.dialogue.keyword.stream")
    yield sleep(15)
    yield session.call("rie.dialogue.keyword.clear")
    yield session.call("rie.dialogue.keyword.close")

def handle_x_question(session):
    global sess
    sess = session
    question = "Lets try a harder one, what is the past tense of eat?"
    keywords = ["ate", "8", "eight", "eyt"]
    @inlineCallbacks
    def on_keyword(frame):
        global sess
        c = frame["data"]["body"]["certainty"]
        print("certainty ",c, ": ",frame)
        if ("certainty" in frame["data"]["body"] and
			frame["data"]["body"]["certainty"] > 0.45):
                yield sess.call("rie.dialogue.say_animated",
						text="Good job, the past tense is ate!")
                yield sess.call("rom.optional.behavior.play", name="BlocklyHappy")
        else:
             yield sess.call("rie.dialogue.say_animated",
						text="You were wrong!")
    yield session.call("rie.dialogue.config.language", lang="en")
    yield session.call("rie.dialogue.keyword.language", lang="en")
    yield session.call("rie.dialogue.say_animated",
						text=question)
    yield session.call("rie.dialogue.keyword.add",
						keywords=keywords) #["yes", "definitely"])
    yield session.subscribe(on_keyword, "rie.dialogue.keyword.stream")
    yield session.call("rie.dialogue.keyword.stream")
    yield sleep(15)
    yield session.call("rie.dialogue.keyword.clear")
    yield session.call("rie.dialogue.keyword.close")
 
 
@inlineCallbacks
def handle_second_question(session):
    question = "What word should you use to reject an offer?"
    answers = {"no": ["no", "No", "nope"]}
    answer = yield session.call("rie.dialogue.ask", question=question, answers=answers)

    if answer == "no":
        yield session.call("rie.dialogue.say_animated", text="Correct!")
        yield session.call("rom.optional.behavior.play", name="BlocklyHappy")
    else:
        yield session.call("rie.dialogue.say",
                           text="I did not quite catch what you said")
    yield session.call("rie.dialogue.stop")


@inlineCallbacks
def handle_third_question(session):
    question = "What should you first say when you meet someone you know?"
    answers = {"hello": ["hello", "Hello", "hell o", "hi", "hoi", "hola"]}
    answer = yield session.call("rie.dialogue.ask", question=question, answers=answers)
 
    if answer == "hello":
        yield session.call("rie.dialogue.say_animated", text="That is correct!")
    else:
        yield session.call("rie.dialogue.say",
                           text="Sorry. I didn't hear you or you were wrong. What should you first say when you meet someone you know?")
    yield session.call("rie.dialogue.stop")
 
 
@inlineCallbacks
def handle_fourth_question(session):
    question = "What is the opposite of no?"
    answers = {"yes": ["yes", "yeah"], "super": ["super", "the best", "definitely", "sure"]}
    answer = yield session.call("rie.dialogue.ask", question=question, answers=answers)
 
    if answer == "yes":
        yield session.call("rie.dialogue.say_animated",
                           text="Good to hear that you know the opposite of no. Try to use it often.")
    elif answer == "super":
        yield session.call("rie.dialogue.say",
                           text="You are close. Try better for the next session?")
        yield session.call("rom.optional.behavior.play", name="BlocklyHappy")
    else:
        yield session.call("rie.dialogue.say",
                           text="Sorry. What did you say? Don't you think you might be wrong?")
    yield session.call("rie.dialogue.stop")
    session.leave() # Close the connection with the robot
        
wamp = Component(
	transports=[{
		"url": "ws://wamp.robotsindeklas.nl",
		"serializers": ["msgpack"],
		"max_retries": 0
	}],
	realm="rie.66335d98c887f6d074f02f85",
)

wamp.on_join(main)

if __name__ == "__main__":
	run([wamp])
