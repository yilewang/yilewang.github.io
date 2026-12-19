"""
The talk as click-through pieces (Manim Slides): Video 1, then Video 2 cut at
its natural pauses. `build_talk.py` turns the pieces into the web page.

    manim-slides render --quality=h --fps 30 talk.py Talk
    python build_talk.py
"""
from manim_slides import Slide

from clips import video1, video2


class Talk(Slide):
    def construct(self):
        self.wait_time_between_slides = 0.1
        video1(self)
        self.next_slide()
        video2(self, pause=self.next_slide, lead=0)
