from manim import *
import json

with open("slides.json") as f:
    slides = json.load(f)

class SlideScene(Scene):
    def construct(self):
        for i, slide in enumerate(slides):
            title = Text(slide["title"], font_size=48).to_edge(UP)
            bullets = VGroup(*[
                Text("- " + b, font_size=28)
                for b in slide["bullets"]
            ])
            bullets.arrange(DOWN, aligned_edge=LEFT).next_to(title, DOWN, buff=0.8).shift(LEFT*2)
            
            self.play(FadeIn(title, shift=UP))
            for b in bullets:
                self.play(Write(b), run_time=0.6)
            self.wait(1.5)

            if i < len(slides) - 1:
                self.play(FadeOut(title), FadeOut(bullets))
