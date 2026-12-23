"""A Dutch tutor for numbers and emotions, controlled with ArUco cards."""

from typing import NamedTuple

from ..emotions import Emotion, express
from ..robot import YES_ANSWERS

NUMBERS = {
    1: ("one", "een"),
    2: ("two", "twee"),
    3: ("three", "drie"),
    4: ("four", "vier"),
    5: ("five", "vijf"),
    6: ("six", "zes"),
    7: ("seven", "zeven"),
    8: ("eight", "acht"),
    9: ("nine", "negen"),
    10: ("ten", "tien"),
}


class Feeling(NamedTuple):
    emotion: Emotion
    english: str
    dutch: str


# Keyed by the card that stands for each feeling
FEELINGS = {
    1: Feeling(Emotion.GRIEF, "sad", "Ik ben verdrietig"),
    2: Feeling(Emotion.JOY, "happy", "Ik ben blij"),
    3: Feeling(Emotion.TERROR, "scared", "Ik ben bang"),
    4: Feeling(Emotion.RAGE, "angry", "Ik ben boos"),
}

# (question, correct card)
EXAM = (
    ("Show me the card which means, I am sad", 1),
    ("Show me the card which means, I am scared", 3),
    (
        "You received a surprise birthday gift from your best friend. "
        "What emotion would you feel?",
        2,
    ),
    (
        "You see a friend at school who is sitting alone and crying. "
        "How do you think your friend feels?",
        1,
    ),
    ("Your sibling breaks your favorite toy. How do you feel?", 4),
)

TEACH_NUMBERS, QUIZ_NUMBERS, EMOTIONS, SWITCH_OFF = 1, 2, 3, 5


async def dutch_tutor(robot):
    """Pick a lesson with a card: 1 numbers, 2 number quiz, 3 emotions, 5 stop."""
    lessons = {
        TEACH_NUMBERS: teach_number,
        QUIZ_NUMBERS: quiz_number,
        EMOTIONS: emotions_lesson,
    }
    while True:
        await robot.stand()
        await robot.say("Show me a card between one and three", "en")
        card = await robot.read_card()
        if card == SWITCH_OFF:
            await robot.say("You want to turn me off!")
            await express(robot, Emotion.SADNESS)
            return
        if card in lessons:
            await lessons[card](robot)
        await robot.wait(1)


async def ask_for_number(robot, prompt):
    """Ask for a card until it shows a number the tutor knows."""
    while True:
        await robot.say(prompt, "en")
        await robot.wait(2)
        number = await robot.read_card()
        if number in NUMBERS:
            return number


async def teach_number(robot):
    await robot.say("Welcome to the tutor mode, I will teach you numbers in Dutch")
    number = await ask_for_number(robot, "Show me the number you want to learn")
    await translate_number(robot, number)

    answer = await robot.ask(
        "Did you learn the number or should I repeat?", YES_ANSWERS
    )
    if answer == "yes":
        await express(robot, Emotion.JOY)
        await robot.say("I'm glad I taught you something new!")
    else:
        await express(robot, Emotion.ANGER)
        await robot.say("I will repeat")
        await translate_number(robot, number)


async def translate_number(robot, number):
    english, dutch = NUMBERS[number]
    await robot.say(f"In Dutch, {english} is called", "en")
    await robot.say(dutch, "nl")
    await robot.set_language("en")


async def quiz_number(robot):
    await robot.say("Welcome to the exam mode. I will explain the rules")
    await robot.say("You have to answer questions about numbers")
    number = await ask_for_number(robot, "Show me a number")
    english, dutch = NUMBERS[number]

    # Listen in Dutch, because the answer is a Dutch word.
    await robot.set_language("nl")
    answer = await robot.ask(
        f"How do you say {english} in Dutch?", {"correct": [dutch]}
    )
    await robot.set_language("en")
    if answer == "correct":
        await express(robot, Emotion.ECSTASY)
        await robot.say("You were correct!")
    else:
        await robot.say("Game over!")
        await express(robot, Emotion.GRIEF)


async def emotions_lesson(robot):
    await robot.play("BlocklyWaveRightArm")
    await robot.say("Hello, let's learn emotions in Dutch!", "en")
    await robot.say(
        "Pay attention to the emotion I am going to show and its corresponding number"
    )

    while True:
        await show_feelings(robot)
        answer = await robot.ask(
            "Did you learn all the emotions or should I repeat?", YES_ANSWERS
        )
        if answer == "yes":
            break
        await robot.play("BlocklyShrug")
        await robot.say("I will now repeat it")

    await robot.stand()
    await robot.say("Welcome to the exam mode, get ready to show me the cards")
    for question, correct_card in EXAM:
        await exam_question(robot, question, correct_card)

    await robot.stand()
    await robot.say("You have now learned emotions in Dutch! Thanks for playing", "en")
    await robot.play("BlocklyWaveRightArm")


async def show_feelings(robot):
    for card, feeling in FEELINGS.items():
        await robot.stand()
        await robot.say(f"Number {card}", "en")
        await express(robot, feeling.emotion)
        await robot.say(feeling.dutch, "nl")
    await robot.set_language("en")


async def exam_question(robot, question, correct_card):
    """Repeat a question until the right card is shown."""
    feeling = FEELINGS[correct_card]
    while True:
        await robot.say(question, "en")
        card = await robot.read_card()
        if card == correct_card:
            await robot.play("BlocklyApplause")
            await robot.say(f"Correct! The answer is {feeling.english}. In Dutch:")
            await robot.say(feeling.dutch, "nl")
            return
        await robot.play("BlocklyShrug")
        await robot.say("That's not correct, let's try again")
