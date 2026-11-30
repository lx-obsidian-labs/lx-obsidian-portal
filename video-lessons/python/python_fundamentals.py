from manim import *

# LX Obsidian Labs — paced, text-led Python lessons.
# Voice-over is intentionally left separate so narration can be recorded later.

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
    takeaway_text = ""

    def setup(self):
        self.camera.background_color = BG

    def heading(self):
        brand = Text("LX OBSIDIAN LEARN", font_size=19, color=CYAN, weight=SEMIBOLD)
        brand.to_edge(UP, buff=0.28)
        title = Text(self.title, font_size=39, color=WHITE, weight=BOLD)
        title.next_to(brand, DOWN, buff=0.22)
        self.play(FadeIn(brand, shift=DOWN * 0.12), Write(title), run_time=1.8)
        if self.subtitle:
            sub = Text(self.subtitle, font_size=21, color=MUTED)
            sub.next_to(title, DOWN, buff=0.14)
            self.play(FadeIn(sub), run_time=0.8)
            self.wait(1.2)
        else:
            self.wait(1.0)
        return VGroup(brand, title)

    def code_panel(self, lines, font_size=27):
        code = VGroup(*[
            Text(line if line else " ", font="DejaVu Sans Mono", font_size=font_size, color=WHITE)
            for line in lines
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.19)
        panel = RoundedRectangle(
            corner_radius=0.18,
            width=max(7.0, code.width + 0.8),
            height=code.height + 0.65,
            stroke_color="#303949",
            stroke_width=1.5,
            fill_color=PANEL,
            fill_opacity=1,
        )
        code.move_to(panel.get_center())
        return VGroup(panel, code)

    def reveal_code(self, code, line_count, run_time=0.75):
        # Reveal each line deliberately, leaving room for a future voice-over.
        for index in range(line_count):
            self.play(FadeIn(code[1][index], shift=RIGHT * 0.12), run_time=run_time)
            self.wait(0.55)

    def note(self, message, color=CYAN, font_size=24):
        item = Text(message, font_size=font_size, color=color, weight=MEDIUM)
        item.move_to(DOWN * 2.25)
        self.play(FadeIn(item, shift=UP * 0.12), run_time=0.8)
        self.wait(2.0)
        return item

    def takeaway(self, message=None):
        line = Text(message or self.takeaway_text, font_size=23, color=GREEN, weight=SEMIBOLD)
        line.to_edge(DOWN, buff=0.38)
        self.play(FadeIn(line, shift=UP * 0.12), run_time=0.9)
        self.wait(3.0)

    def section_pause(self):
        self.wait(1.5)


class PythonVariables(PythonMicroLesson):
    title = "Variables"
    subtitle = "A name that refers to a value"
    takeaway_text = "A variable gives a value a reusable name."

    def construct(self):
        self.heading()
        code = self.code_panel(['name = "Ava"', "age = 21"])
        code.move_to(UP * 0.15)
        self.play(FadeIn(code[0]), run_time=0.8)
        self.reveal_code(code, 2)
        self.note("The equals sign assigns a value to a name.")
        name_value = Text('name  →  "Ava"', font_size=34, color=YELLOW)
        age_value = Text("age   →  21", font_size=34, color=CYAN)
        values = VGroup(name_value, age_value).arrange(DOWN, buff=0.28)
        values.next_to(code, DOWN, buff=0.45)
        self.play(Write(name_value), run_time=1.1)
        self.wait(1.0)
        self.play(Write(age_value), run_time=1.1)
        self.wait(2.0)
        self.takeaway()


class PythonDataTypes(PythonMicroLesson):
    title = "Basic data types"
    subtitle = "Python values have different kinds"
    takeaway_text = "Choose a type that matches the data you need."

    def construct(self):
        self.heading()
        examples = [
            ("str", '"hello"', CYAN, "Text"),
            ("int", "42", BLUE, "Whole number"),
            ("float", "3.14", YELLOW, "Decimal number"),
            ("bool", "True", GREEN, "True or false"),
        ]
        cards = VGroup()
        for label, value, color, meaning in examples:
            rect = RoundedRectangle(corner_radius=0.14, width=2.85, height=1.65,
                                    stroke_color=color, fill_color=PANEL, fill_opacity=1)
            name = Text(label, font_size=27, color=color, weight=BOLD)
            val = Text(value, font_size=25, color=WHITE)
            desc = Text(meaning, font_size=16, color=MUTED)
            name.move_to(rect.get_center() + UP * 0.42)
            val.move_to(rect.get_center() + DOWN * 0.02)
            desc.move_to(rect.get_center() + DOWN * 0.48)
            cards.add(VGroup(rect, name, val, desc))
        cards.arrange_in_grid(rows=2, cols=2, buff=0.32)
        cards.scale(0.88).move_to(UP * 0.05)
        for card in cards:
            self.play(FadeIn(card, shift=UP * 0.12), run_time=0.75)
            self.wait(1.0)
        self.note("The type tells Python how to interpret a value.")
        self.takeaway()


class PythonOperators(PythonMicroLesson):
    title = "Operators"
    subtitle = "Operators perform actions on values"
    takeaway_text = "Operators let you calculate and compare values."

    def construct(self):
        self.heading()
        code = self.code_panel(["total = 8 + 4", "is_ready = total >= 12"], font_size=26)
        code.move_to(UP * 0.45)
        self.play(FadeIn(code[0]), run_time=0.8)
        self.reveal_code(code, 2)
        self.note("First, Python adds 8 and 4.")
        result = Text("8 + 4 = 12", font_size=42, color=GREEN, weight=BOLD)
        result.next_to(code, DOWN, buff=0.42)
        self.play(Write(result), run_time=1.2)
        self.wait(2.0)
        comparison = Text("12 >= 12  →  True", font_size=31, color=YELLOW)
        comparison.next_to(result, DOWN, buff=0.28)
        self.play(Write(comparison), run_time=1.2)
        self.wait(2.0)
        self.takeaway()


class PythonStrings(PythonMicroLesson):
    title = "Strings"
    subtitle = "Text is stored as a string"
    takeaway_text = "Use quotes for text; + can join strings."

    def construct(self):
        self.heading()
        code = self.code_panel(['first = "Hello"', 'second = "Python"',
                                'message = first + " " + second'], font_size=23)
        code.move_to(UP * 0.35)
        self.play(FadeIn(code[0]), run_time=0.8)
        self.reveal_code(code, 3, run_time=0.8)
        self.note("The plus sign joins text when both values are strings.")
        output = Text("Hello Python", font_size=43, color=CYAN, weight=BOLD)
        output.next_to(code, DOWN, buff=0.4)
        self.play(Write(output), run_time=1.3)
        self.wait(2.5)
        self.takeaway()


class PythonConditionals(PythonMicroLesson):
    title = "Conditions"
    subtitle = "Make a decision with if and else"
    takeaway_text = "if and else let your program choose a path."

    def construct(self):
        self.heading()
        code = self.code_panel([
            "temperature = 30",
            "if temperature > 25:",
            '    print("Warm day")',
            "else:",
            '    print("Cool day")',
        ], font_size=22)
        code.move_to(UP * 0.15)
        self.play(FadeIn(code[0]), run_time=0.8)
        self.reveal_code(code, 5, run_time=0.65)
        self.note("Python checks whether 30 is greater than 25.", color=YELLOW)
        condition = Text("30 > 25  →  True", font_size=34, color=GREEN)
        condition.next_to(code, DOWN, buff=0.42)
        self.play(Write(condition), run_time=1.1)
        self.wait(1.5)
        answer = Text('"Warm day" is printed', font_size=29, color=CYAN)
        answer.next_to(condition, DOWN, buff=0.25)
        self.play(FadeIn(answer), run_time=0.9)
        self.wait(2.0)
        self.takeaway()


class PythonLoops(PythonMicroLesson):
    title = "Loops"
    subtitle = "Repeat an action without rewriting it"
    takeaway_text = "A loop repeats instructions for each item or step."

    def construct(self):
        self.heading()
        code = self.code_panel(["for number in range(1, 4):", "    print(number)"], font_size=25)
        code.move_to(UP * 0.5)
        self.play(FadeIn(code[0]), run_time=0.8)
        self.reveal_code(code, 2)
        self.note("range(1, 4) produces 1, 2 and 3.")
        outputs = VGroup(*[
            Text(str(n), font_size=48, color=CYAN, weight=BOLD)
            for n in (1, 2, 3)
        ]).arrange(RIGHT, buff=1.2)
        outputs.next_to(code, DOWN, buff=0.6)
        for item in outputs:
            self.play(FadeIn(item, scale=0.7), run_time=0.75)
            self.wait(1.2)
        self.wait(2.0)
        self.takeaway()


class PythonFunctions(PythonMicroLesson):
    title = "Functions"
    subtitle = "Package reusable instructions"
    takeaway_text = "Define once; call the function whenever you need it."

    def construct(self):
        self.heading()
        code = self.code_panel([
            "def greet(name):",
            '    return "Hello, " + name',
            "",
            'message = greet("Ava")',
        ], font_size=22)
        code.move_to(UP * 0.35)
        self.play(FadeIn(code[0]), run_time=0.8)
        self.reveal_code(code, 4, run_time=0.7)
        self.note("def creates the function; name is its input.")
        callout = Text("greet receives the value: Ava", font_size=27, color=YELLOW)
        callout.next_to(code, DOWN, buff=0.38)
        self.play(Write(callout), run_time=1.1)
        self.wait(1.7)
        output = Text('"Hello, Ava"', font_size=39, color=GREEN, weight=BOLD)
        output.next_to(callout, DOWN, buff=0.28)
        self.play(Write(output), run_time=1.2)
        self.wait(2.5)
        self.takeaway()


class PythonLists(PythonMicroLesson):
    title = "Lists"
    subtitle = "Keep an ordered collection of values"
    takeaway_text = "Python lists use zero-based indexes: the first item is [0]."

    def construct(self):
        self.heading()
        code = self.code_panel(['fruits = ["apple", "pear", "mango"]',
                                "print(fruits[0])"], font_size=21)
        code.move_to(UP * 0.55)
        self.play(FadeIn(code[0]), run_time=0.8)
        self.reveal_code(code, 2)
        self.note("Each item has a position called an index.")
        cells = VGroup()
        for index, fruit in enumerate(("apple", "pear", "mango")):
            rect = RoundedRectangle(corner_radius=0.12, width=2.25, height=1.35,
                                    stroke_color=BLUE, fill_color=PANEL, fill_opacity=1)
            idx = Text(f"index {index}", font_size=18, color=CYAN)
            val = Text(fruit, font_size=23, color=WHITE)
            idx.move_to(rect.get_top() + DOWN * 0.28)
            val.move_to(rect.get_center() + DOWN * 0.12)
            cells.add(VGroup(rect, idx, val))
        cells.arrange(RIGHT, buff=0.22).scale(0.9).next_to(code, DOWN, buff=0.42)
        for cell in cells:
            self.play(FadeIn(cell, shift=UP * 0.12), run_time=0.7)
            self.wait(0.8)
        self.play(Indicate(cells[0], color=YELLOW), run_time=1.0)
        self.wait(1.5)
        result = Text("fruits[0]  →  apple", font_size=29, color=GREEN)
        result.to_edge(DOWN, buff=0.95)
        self.play(Write(result), run_time=1.0)
        self.wait(2.0)
        self.takeaway()
