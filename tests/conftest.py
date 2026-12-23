"""A stand-in robot, so the demos can be tested without hardware."""

import pytest
from twisted.internet.defer import Deferred, succeed

from social_robotics.robot import Robot


class OutOfInput(Exception):
    """The demo asked for more cards or answers than the test supplied."""


class FakeSubscription:
    def unsubscribe(self):
        return succeed(None)


class FakeSession:
    def __init__(self, cards=(), answers=()):
        self.cards = iter(cards)
        self.answers = iter(answers)
        self.calls = []
        self.handlers = {}

    def call(self, procedure, **kwargs):
        self.calls.append((procedure, kwargs))
        if procedure == "rie.vision.card.read":
            card = self._next(self.cards)
            return succeed([{"data": {"body": [[0, 0, 0, 0, 0, card]]}}])
        if procedure == "rie.dialogue.ask":
            return succeed(self._next(self.answers))
        return succeed(None)

    def subscribe(self, handler, topic):
        self.handlers[topic] = handler
        return succeed(FakeSubscription())

    @staticmethod
    def _next(values):
        try:
            return next(values)
        except StopIteration:
            raise OutOfInput from None

    @property
    def spoken(self):
        return [
            kwargs["text"]
            for procedure, kwargs in self.calls
            if procedure.startswith("rie.dialogue.say")
        ]

    @property
    def moves(self):
        return [
            kwargs["frames"]
            for procedure, kwargs in self.calls
            if procedure == "rom.actuator.motor.write"
        ]


class FakeRobot(Robot):
    async def wait(self, seconds):
        pass


@pytest.fixture
def play():
    """Run a demo to the end, or until its input runs out; return the session."""

    def run(demo, cards=(), answers=()):
        session = FakeSession(cards, answers)
        outcome = []
        Deferred.fromCoroutine(demo(FakeRobot(session))).addBoth(outcome.append)
        assert outcome, "the demo is still waiting for something"
        if outcome[0] is not None:
            outcome[0].trap(OutOfInput)
        session.finished = outcome[0] is None
        return session

    return run
