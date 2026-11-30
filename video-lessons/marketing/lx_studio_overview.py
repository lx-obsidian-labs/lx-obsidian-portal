from manim import *

# LX Obsidian Labs — studio overview film.
# Silent by design: narration/music can be added as a separate editorial pass.

INK = "#08090C"
PANEL = "#151922"
WHITE = "#F7F8FB"
MUTED = "#A7B0C0"
BLUE = "#2E6BFF"
CYAN = "#65D9FF"
GREEN = "#65D6A0"


class LXStudioOverview(Scene):
    def construct(self):
        self.camera.background_color = INK

        brand = Text("LX OBSIDIAN LABS", font_size=25, color=CYAN, weight=SEMIBOLD)
        brand.to_edge(UP, buff=0.45)
        self.play(FadeIn(brand, shift=DOWN * 0.2), run_time=1.2)

        title = Text("Technology should move your business forward.", font_size=42,
                     color=WHITE, weight=BOLD, line_spacing=0.9)
        title.scale_to_fit_width(11.8).move_to(UP * 0.8)
        sub = Text("We turn real challenges into practical digital solutions.",
                   font_size=24, color=MUTED).next_to(title, DOWN, buff=0.35)
        self.play(Write(title), run_time=2.8)
        self.play(FadeIn(sub, shift=UP * 0.15), run_time=1.2)
        self.wait(2.0)

        self.play(FadeOut(title), FadeOut(sub), run_time=0.8)
        offerings = [
            ("01", "SOFTWARE", "Web platforms &\nbusiness systems", BLUE),
            ("02", "MOBILE", "Useful apps for\npeople on the move", CYAN),
            ("03", "APPLIED AI", "Automation that\nreduces repetitive work", GREEN),
        ]
        cards = VGroup()
        for number, heading, detail, accent in offerings:
            frame = RoundedRectangle(corner_radius=0.22, width=3.65, height=3.0,
                                     stroke_color=accent, stroke_width=2,
                                     fill_color=PANEL, fill_opacity=1)
            num = Text(number, font_size=20, color=accent, weight=BOLD)
            head = Text(heading, font_size=27, color=WHITE, weight=BOLD)
            desc = Text(detail, font_size=21, color=MUTED, line_spacing=0.9)
            num.move_to(frame.get_top() + DOWN * 0.42)
            head.move_to(frame.get_center() + UP * 0.2)
            desc.move_to(frame.get_center() + DOWN * 0.72)
            cards.add(VGroup(frame, num, head, desc))
        cards.arrange(RIGHT, buff=0.35).move_to(ORIGIN)
        for card in cards:
            self.play(FadeIn(card, shift=UP * 0.25), run_time=1.0)
            self.wait(1.0)
        self.wait(2.0)

        self.play(FadeOut(cards), run_time=0.8)
        process_title = Text("A clear process. Built around your needs.",
                             font_size=37, color=WHITE, weight=BOLD)
        process_title.to_edge(UP, buff=1.1)
        self.play(Write(process_title), run_time=1.8)

        steps = [
            ("01", "LISTEN", "Understand the\nproblem"),
            ("02", "PLAN", "Agree on scope\nand priorities"),
            ("03", "BUILD", "Engineer, test\nand refine"),
            ("04", "SUPPORT", "Launch and\nkeep improving"),
        ]
        step_groups = VGroup()
        for number, name, detail in steps:
            circle = Circle(radius=0.38, color=BLUE, stroke_width=3)
            n = Text(number, font_size=19, color=CYAN, weight=BOLD).move_to(circle)
            label = Text(name, font_size=22, color=WHITE, weight=BOLD)
            copy = Text(detail, font_size=18, color=MUTED, line_spacing=0.9)
            label.next_to(circle, DOWN, buff=0.28)
            copy.next_to(label, DOWN, buff=0.22)
            step_groups.add(VGroup(circle, n, label, copy))
        step_groups.arrange(RIGHT, buff=0.65).scale(0.88).move_to(DOWN * 0.35)
        for i, group in enumerate(step_groups):
            self.play(FadeIn(group, shift=UP * 0.18), run_time=0.9)
            if i < len(step_groups) - 1:
                connector = Arrow(group.get_right() + RIGHT * 0.04,
                                  step_groups[i + 1].get_left() + LEFT * 0.04,
                                  buff=0.05, color=BLUE, stroke_width=3,
                                  max_tip_length_to_length_ratio=0.18)
                self.play(GrowArrow(connector), run_time=0.5)
            self.wait(1.0)
        self.wait(2.0)

        self.play(FadeOut(process_title), FadeOut(step_groups), run_time=0.8)
        promise = Text("No technical brief? No problem.", font_size=42,
                       color=WHITE, weight=BOLD).move_to(UP * 0.85)
        support = Text("Bring the challenge. We will help shape the solution.",
                       font_size=24, color=MUTED).next_to(promise, DOWN, buff=0.35)
        self.play(Write(promise), run_time=2.0)
        self.play(FadeIn(support), run_time=1.2)
        self.wait(2.5)

        self.play(FadeOut(promise), FadeOut(support), run_time=0.8)
        logo = Text("LX", font_size=74, color=WHITE, weight=BOLD)
        logo_box = RoundedRectangle(corner_radius=0.25, width=2.0, height=1.6,
                                    stroke_color=BLUE, stroke_width=4,
                                    fill_color=PANEL, fill_opacity=1)
        logo.move_to(logo_box)
        name = Text("OBSIDIAN LABS", font_size=33, color=WHITE, weight=BOLD)
        url = Text("lxobsidianportal.co.za", font_size=23, color=CYAN)
        lockup = VGroup(logo_box, logo, name, url).arrange(DOWN, buff=0.28)
        self.play(FadeIn(logo_box, scale=0.8), FadeIn(logo, scale=0.8), run_time=1.1)
        self.play(Write(name), FadeIn(url), run_time=1.4)
        self.wait(4.0)
