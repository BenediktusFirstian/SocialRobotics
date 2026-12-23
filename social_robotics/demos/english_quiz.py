"""A spoken English quiz using keyword spotting and question-and-answer dialogue."""

MIN_CERTAINTY = 0.45
LISTEN_SECONDS = 15


async def english_quiz(robot):
    """Ask five spoken English questions."""
    await robot.set_language("en")
    await robot.call("rie.dialogue.keyword.language", lang="en")

    await keyword_question(
        robot,
        "What is the past tense of go?",
        keywords=["went", "vent"],
        praise="I agree, the past tense is went!",
    )
    await keyword_question(
        robot,
        "Let's try a harder one, what is the past tense of eat?",
        keywords=["ate", "8", "eight", "eyt"],
        praise="Good job, the past tense is ate!",
    )
    await reject_offer_question(robot)
    await greeting_question(robot)
    await opposite_question(robot)


async def keyword_question(robot, question, keywords, praise):
    """Ask a question and react to every keyword heard while listening."""

    async def on_keyword(frame):
        if frame["data"]["body"].get("certainty", 0) > MIN_CERTAINTY:
            await robot.say_animated(praise)
            await robot.play("BlocklyHappy")
        else:
            await robot.say_animated("You were wrong!")

    await robot.say_animated(question)
    await robot.call("rie.dialogue.keyword.add", keywords=keywords)
    subscription = await robot.listen("rie.dialogue.keyword.stream", on_keyword)
    await robot.wait(LISTEN_SECONDS)
    await subscription.unsubscribe()
    await robot.call("rie.dialogue.keyword.clear")
    await robot.call("rie.dialogue.keyword.close")


async def reject_offer_question(robot):
    answer = await robot.ask(
        "What word should you use to reject an offer?",
        {"no": ["no", "No", "nope"]},
    )
    if answer == "no":
        await robot.say_animated("Correct!")
        await robot.play("BlocklyHappy")
    else:
        await robot.say("I did not quite catch what you said")


async def greeting_question(robot):
    question = "What should you first say when you meet someone you know?"
    answer = await robot.ask(
        question, {"hello": ["hello", "Hello", "hell o", "hi", "hoi", "hola"]}
    )
    if answer == "hello":
        await robot.say_animated("That is correct!")
    else:
        await robot.say(f"Sorry. I didn't hear you or you were wrong. {question}")


async def opposite_question(robot):
    answer = await robot.ask(
        "What is the opposite of no?",
        {
            "yes": ["yes", "yeah"],
            "super": ["super", "the best", "definitely", "sure"],
        },
    )
    if answer == "yes":
        await robot.say_animated(
            "Good to hear that you know the opposite of no. Try to use it often."
        )
    elif answer == "super":
        await robot.say("You are close. Try better for the next session?")
        await robot.play("BlocklyHappy")
    else:
        await robot.say("Sorry. What did you say? Don't you think you might be wrong?")
