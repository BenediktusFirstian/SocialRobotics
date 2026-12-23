import pytest

from social_robotics import motions
from social_robotics.demos import DEMOS
from social_robotics.demos.emotion_mirror import next_mood
from social_robotics.emotions import Emotion, express
from social_robotics.robot import card_number


@pytest.mark.parametrize(
    "frame", [{}, {"data": {}}, {"data": {"body": []}}, {"data": {"body": [[1, 2]]}}]
)
def test_card_number_without_card(frame):
    assert card_number(frame) is None


@pytest.mark.parametrize("emotion", Emotion)
def test_every_emotion_can_be_expressed(play, emotion):
    session = play(lambda robot: express(robot, emotion))
    assert session.finished
    for frames in session.moves:
        times = [frame["time"] for frame in frames]
        assert times == sorted(set(times))


def test_mood_moves_halfway():
    assert next_mood(None, Emotion.GRIEF) is Emotion.GRIEF
    assert next_mood(Emotion.GRIEF, Emotion.ANGER) is Emotion.ECSTASY


def test_emotion_mirror_ignores_unknown_cards(play):
    session = play(DEMOS["emotion-mirror"], cards=[99, 8])
    assert session.moves == [motions.JOY]


def test_english_quiz(play):
    session = play(DEMOS["english-quiz"], answers=["no", None, "super"])
    assert session.finished
    assert "Let's try a harder one, what is the past tense of eat?" in session.spoken
    assert "Correct!" in session.spoken


def test_keyword_certainty(play):
    session = play(DEMOS["english-quiz"], answers=["no", "hello", "yes"])
    heard = session.handlers["rie.dialogue.keyword.stream"]
    heard({"data": {"body": {"certainty": 0.9}}})
    assert session.spoken[-1] == "Good job, the past tense is ate!"
    heard({"data": {"body": {"certainty": 0.1}}})
    assert session.spoken[-1] == "You were wrong!"


def test_gestures(play):
    session = play(DEMOS["gestures"])
    assert session.moves == [motions.SHAKE_HEAD, motions.NOD]


def test_storyteller(play):
    session = play(DEMOS["storyteller"], cards=[7])
    assert session.finished
    assert "7" in session.spoken
    session.handlers["rom.sensor.touch.stream"]({"data": {"body.head.rear": True}})
    assert session.spoken[-1] == "Head is touched!"


def test_tutor_teaches_a_number_and_switches_off(play):
    session = play(DEMOS["dutch-tutor"], cards=[1, 99, 3, 5], answers=["yes"])
    assert session.finished
    assert "drie" in session.spoken
    assert session.moves == [motions.JOY, motions.SADNESS]


@pytest.mark.parametrize(
    "answer, reaction", [("correct", "You were correct!"), (None, "Game over!")]
)
def test_tutor_quizzes_a_number(play, answer, reaction):
    session = play(DEMOS["dutch-tutor"], cards=[2, 4, 5], answers=[answer])
    assert session.finished
    assert reaction in session.spoken


def test_tutor_emotions_exam_repeats_wrong_answers(play):
    cards = [3, 4, 1, 3, 2, 1, 4, 5]  # menu, wrong, five correct answers, off
    session = play(DEMOS["dutch-tutor"], cards=cards, answers=[None, "yes"])
    assert session.finished
    assert session.spoken.count("Number 1") == 2
    assert session.spoken.count("That's not correct, let's try again") == 1
