"""The available demos, by command-line name."""

from .dutch_tutor import dutch_tutor
from .emotion_mirror import emotion_mirror
from .english_quiz import english_quiz
from .gestures import gestures
from .storyteller import storyteller

DEMOS = {
    "english-quiz": english_quiz,
    "gestures": gestures,
    "storyteller": storyteller,
    "emotion-mirror": emotion_mirror,
    "dutch-tutor": dutch_tutor,
}
