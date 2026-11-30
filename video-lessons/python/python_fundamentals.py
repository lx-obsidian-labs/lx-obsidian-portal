from manim import *

# LX Obsidian Labs — Python fundamentals micro-lessons
# Each Scene is designed as a standalone, short, text-led educational clip.
# Audio/TTS is intentionally not coupled to these scenes yet.

BG = "#08090C"
PANEL = "#151922"
BLUE = "#2E6BFF"
CYAN = "#57D7FF"
WHITE = "#F4F6FA"
MUTED = "#A7B0C0"
GREEN = "#62D69B"
YELLOW = "#FFD166"


class PythonMicroLesson(Scene):
    title = "Python fundamentals"
    subtitle = ""
    duration_note = "PYTHON • BEGINNER SERIES"

    def setup(self):
        self.camera.background_color = BG

    def heading(self, title=None, subtitle=None):
        title = title or self.title
        subtitle = subtitle or self.subtitle
        top = Text("LX OBSIDIAN LEARN", font_size=20, color=CYAN, weight=SEMIBOLD)
        top.to_edge(UP, buff=0.34)
        heading = Text(title, font_size=40, color=WHITE, weight=BOLD)
        heading.next_to(top, DOWN, buff=0.28)
        self.play(FadeIn(top, shift=DOWN * 0.12), Write(heading), run_time=1.15)
        if subtitle:
            sub = Text(subtitle, font_size=22, color=MUTED)
            sub.next_to(heading, DOWN, buff=0.18)
            self.play(FadeIn(sub), run_time=0.45)
        self.wait(0.35)
        return VGroup(top, heading)

    def code_panel(self, lines, font_size=30, color=WHITE):
        code = VGroup(*[
            Text(line, font="DejaVu Sans Mono", font_size=font_size, color=color)
            for line in lines
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        panel = RoundedRectangle(
            corner_radius=0.18, width=max(6.4, code.width + 0.9),
            height=code.height + 0.72, stroke_color="#303949",
            stroke_width=1.5, fill_color=PANEL, fill_opacity=1
        )
        code.move_to(panel.get_center())
        return VGroup(panel, code)

    def takeaway(self, text):
        line = Text(text, font_size=25, color=GREEN, weight=SEMIBOLD)
        line.to_edge(DOWN, buff=0.55)
        self.play(FadeIn(line, shift=UP * 0.12), run_time=0.6)
        self.wait(1.0)


class PythonVariables(PythonMicroLesson):
    title = "Variables"
    subtitle = "A name that refers to a value"

    def construct(self):
        self.heading()
        code = self.code_panel(["name = \"Ava\"", "age = 21"])
        code.move_to(ORIGIN)
        self.play(FadeIn(code, shift=UP * 0.2), run_time=0.8)
        self.play(Indicate(code[1][0], color=CYAN), run_time=0.7)
        value = Text("name  →  \"Ava\"", font_size=31, color=YELLOW)
        value.next_to(code, DOWN, buff=0.55)
        self.play(Write(value), run_time=0.7)
        self.takeaway("A variable gives a value a reusable name.")


class PythonDataTypes(PythonMicroLesson):
    title = "Basic data types"
    subtitle = "Python values have different kinds"

    def construct(self):
        self.heading()
        examples = [
            ("str", '"hello"', CYAN),
            ("int", "42", BLUE),
            ("float", "3.14", YELLOW),
            ("bool", "True", GREEN),
        ]
        cards = VGroup()
        for label, value, color in examples:
            rect = RoundedRectangle(
                corner_radius=0.14, width=2.7, height=1.35,
                stroke_color=color, fill_color=PANEL, fill_opacity=1
            )
            name = Text(label, font_size=25, color=color, weight=BOLD)
            val = Text(value, font_size=25, color=WHITE)
            group = VGroup(rect, name, val)
            name.move_to(rect.get_center() + UP * 0.22)
            val.move_to(rect.get_center() + DOWN * 0.28)
            cards.add(group)
        cards.arrange_in_grid(rows=2, cols=2, buff=0.35)
        cards.move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cards], lag_ratio=0.18), run_time=1.5)
        self.takeaway("Choose a type that matches the data you need.")


class PythonOperators(PythonMicroLesson):
    title = "Operators"
    subtitle = "Operators perform actions on values"

    def construct(self):
        self.heading()
        code = self.code_panel(["total = 8 + 4", "is_ready = total >= 12"])
        code.move_to(UP * 0.15)
        self.play(FadeIn(code), run_time=0.8)
        result = Text("12", font_size=62, color=GREEN, weight=BOLD)
        result.next_to(code, DOWN, buff=0.4)
        self.play(TransformFromCopy(code[1][0], result), run_time=0.9)
        tags = Text("Arithmetic:  +  −  ×  ÷     Comparison:  ==  !=  >=  <=", font_size=21, color=MUTED)
        tags.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(tags), run_time=0.6)
        self.wait(1.1)


class PythonStrings(PythonMicroLesson):
    title = "Strings"
    subtitle = "Text is stored as a string"

    def construct(self):
        self.heading()
        code = self.code_panel(['first = "Hello"', 'second = "Python"', 'message = first + " " + second'])
        code.move_to(UP * 0.05)
        self.play(FadeIn(code), run_time=0.8)
        output = Text("Hello Python", font_size=42, color=CYAN, weight=BOLD)
        output.next_to(code, DOWN, buff=0.42)
        self.play(Write(output), run_time=0.9)
        self.takeaway("Use quotes for text; + can join strings.")


class PythonConditionals(PythonMicroLesson):
    title = "Conditions"
    subtitle = "Make a decision with if and else"

    def construct(self):
        self.heading()
        code = self.code_panel([
            "temperature = 30",
            "if temperature > 25:",
            '    print("Warm day")',
            "else:",
            '    print("Cool day")',
        ], font_size=25)
        code.move_to(ORIGIN)
        self.play(FadeIn(code), run_time=0.9)
        self.play(Indicate(code[1][2], color=YELLOW), run_time=0.7)
        answer = Text("30 > 25  →  Warm day", font_size=30, color=GREEN)
        answer.to_edge(DOWN, buff=0.5)
        self.play(Write(answer), run_time=0.8)
        self.wait(1.0)


class PythonLoops(PythonMicroLesson):
    title = "Loops"
    subtitle = "Repeat an action without rewriting it"

    def construct(self):
        self.heading()
        code = self.code_panel(["for number in range(1, 4):", "    print(number)"], font_size=27)
        code.move_to(UP * 0.5)
        self.play(FadeIn(code), run_time=0.8)
        outputs = VGroup(*[
            Text(str(n), font_size=42, color=CYAN, weight=BOLD)
            for n in (1, 2, 3)
        ]).arrange(RIGHT, buff=1.0)
        outputs.next_to(code, DOWN, buff=0.65)
        for item in outputs:
            self.play(FadeIn(item, scale=0.7), run_time=0.45)
        self.takeaway("A loop repeats instructions for each item or step.")


class PythonFunctions(PythonMicroLesson):
    title = "Functions"
    subtitle = "Package reusable instructions"

    def construct(self):
        self.heading()
        code = self.code_panel([
            "def greet(name):",
            '    return "Hello, " + name',
            "",
            'message = greet("Ava")',
        ], font_size=25)
        code.move_to(UP * 0.25)
        self.play(FadeIn(code), run_time=0.8)
        output = Text('"Hello, Ava"', font_size=38, color=GREEN, weight=BOLD)
        output.next_to(code, DOWN, buff=0.4)
        self.play(Write(output), run_time=0.8)
        self.takeaway("Define once; call the function whenever you need it.")


class PythonLists(PythonMicroLesson):
    title = "Lists"
    subtitle = "Keep an ordered collection of values"

    def construct(self):
        self.heading()
        code = self.code_panel(['fruits = ["apple", "pear", "mango"]', "print(fruits[0])"], font_size=25)
        code.move_to(UP * 0.25)
        self.play(FadeIn(code), run_time=0.8)
        cells = VGroup()
        for index, fruit in enumerate(("apple", "pear", "mango")):
            rect = RoundedRectangle(
                corner_radius=0.12, width=2.2, height=1.15,
                stroke_color=BLUE, fill_color=PANEL, fill_opacity=1
            )
            idx = Text(str(index), font_size=20, color=CYAN)
            val = Text(fruit, font_size=23, color=WHITE)
            idx.move_to(rect.get_top() + DOWN * 0.25)
            val.move_to(rect.get_center() + DOWN * 0.12)
            cells.add(VGroup(rect, idx, val))
        cells.arrange(RIGHT, buff=0.22).next_to(code, DOWN, buff=0.45)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in cells], lag_ratio=0.2), run_time=1.2)
        self.play(Indicate(cells[0], color=YELLOW), run_time=0.65)
        self.takeaway("Python lists use zero-based indexes: the first item is [0].")
