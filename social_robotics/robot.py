"""A small wrapper around the robot's WAMP session."""

from autobahn.twisted.component import Component, run
from autobahn.twisted.util import sleep
from twisted.internet.defer import Deferred

ROUTER_URL = "ws://wamp.robotsindeklas.nl"

YES_ANSWERS = {"yes": ["yes", "yeah", "ye", "yap", "yo", "yesir", "sure"]}


def card_number(frame):
    """Return the ArUco card number in a camera frame, or None if there is none."""
    cards = frame.get("data", {}).get("body", [])
    if cards and len(cards[0]) == 6:
        return cards[0][5]
    return None


class Robot:
    """Readable names for the remote calls that the demos use."""

    def __init__(self, session):
        self.session = session

    async def call(self, procedure, **kwargs):
        return await self.session.call(procedure, **kwargs)

    async def wait(self, seconds):
        await sleep(seconds)

    # Speech

    async def set_language(self, language):
        await self.call("rie.dialogue.config.language", lang=language)

    async def say(self, text, language=None):
        """Speak. Passing a language also makes it the current one."""
        if language:
            await self.set_language(language)
        await self.call("rie.dialogue.say", text=text)

    async def say_animated(self, text):
        await self.call("rie.dialogue.say_animated", text=text)

    async def ask(self, question, answers):
        """Ask a question; return the key of the recognised answer, or None."""
        answer = await self.call("rie.dialogue.ask", question=question, answers=answers)
        await self.call("rie.dialogue.stop")
        return answer if answer in answers else None

    # Movement

    async def play(self, behavior):
        """Play one of the robot's built-in behaviours."""
        await self.call("rom.optional.behavior.play", name=behavior)

    async def stand(self):
        await self.play("BlocklyStand")

    async def move(self, frames, **options):
        await self.call("rom.actuator.motor.write", frames=frames, **options)

    # Sensing

    async def read_card(self):
        """Wait for a card and return its number, or None if it was unreadable."""
        frames = await self.call("rie.vision.card.read")
        return card_number(frames[0]) if frames else None

    async def listen(self, topic, handler):
        """Start a sensor stream, passing every frame to an async handler."""
        subscription = await self.session.subscribe(
            lambda frame: Deferred.fromCoroutine(handler(frame)), topic
        )
        await self.call(topic)
        return subscription


def run_demo(demo, realm):
    """Connect to the robot, run one demo, then disconnect."""

    def on_join(session, details):
        async def start():
            try:
                await demo(Robot(session))
            finally:
                if session.is_attached():
                    session.leave()

        return Deferred.fromCoroutine(start())

    component = Component(
        transports=[{"url": ROUTER_URL, "serializers": ["msgpack"], "max_retries": 0}],
        realm=realm,
    )
    component.on_join(on_join)
    run([component])
