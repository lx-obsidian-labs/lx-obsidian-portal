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



    def extended_chapters(self, chapters):
        # Additional instructional material: each chapter has a concept, worked
        # example and checkpoint. These are deliberate teaching beats, not padding.
        for index, (heading, explanation, example, checkpoint) in enumerate(chapters, start=1):
            title = Text(f"{index:02d}  {heading}", font_size=31, color=CYAN, weight=BOLD)
            title.to_edge(UP, buff=0.72)
            body = Text(explanation, font_size=22, color=WHITE, line_spacing=0.95)
            body.scale_to_fit_width(11.8).next_to(title, DOWN, buff=0.42)
            code = Text(example, font="DejaVu Sans Mono", font_size=23, color=GREEN, line_spacing=0.9)
            code.scale_to_fit_width(11.4).move_to(ORIGIN + DOWN * 0.25)
            panel = RoundedRectangle(corner_radius=0.18, width=12.0, height=max(1.1, code.height + 0.55),
                                     stroke_color="#303949", fill_color=PANEL, fill_opacity=1)
            panel.move_to(code.get_center())
            code.move_to(panel.get_center())
            question = Text("CHECKPOINT  ·  " + checkpoint, font_size=19, color=YELLOW)
            question.scale_to_fit_width(11.6).to_edge(DOWN, buff=0.62)
            group = VGroup(title, body, panel, code, question)
            self.play(FadeIn(group, shift=UP * 0.12), run_time=0.85)
            self.wait(12.0)
            self.play(FadeOut(group), run_time=0.45)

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
        self.extended_chapters([["Assignment versus equality","Assignment stores a value under a name. A single equals sign is not a comparison.","score = 10","What value is stored in score?"],["Update a variable","The new assignment replaces the previous value bound to that name.","score = score + 5","What is score after the update?"],["Naming rules","Names can contain letters, digits and underscores; they cannot begin with a digit.","student_name = 'Ava'","Which name is invalid: user2, 2user, user_name?"],["Readable names","Prefer descriptive names that reveal the purpose of the value.","total_price = 149.50","Improve the name x for a customer's age."],["Case sensitivity","Python treats differently cased names as separate identifiers.","count = 3\nCount = 8","What does print(count) display?"],["Multiple assignment","You can assign values to multiple names in one statement.","x, y = 4, 9","Swap x and y without a third variable."],["Constants by convention","Uppercase names signal values intended to stay constant.","TAX_RATE = 0.15","Why is the uppercase style useful?"],["Input and assignment","input() returns text; assign it to a meaningful variable.","city = input('City: ')","What type is city before conversion?"],["Convert numeric input","Convert text to int or float before arithmetic.","age = int(input('Age: '))","Why would '20' + 1 fail?"],["Inspect a value","print() displays a value; type() identifies its type.","print(type(age))","What does type(3.5) report?"],["Trace assignments","Follow each assignment in order to determine the final value.","a = 2\na = a * 3","What is a at the end?"],["Mini challenge","Create a name, a year, and a calculated age next year.","age_next_year = age + 1","Write the assignment for your own example."]])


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
        self.extended_chapters([["Strings","A string stores text inside quotes. Quotes are not part of the value.","name = 'Ava'","Which is text: 7 or '7'?"],["Integers","An int represents a whole number without a decimal fraction.","items = 12","Is -4 an integer?"],["Floating-point values","A float represents a number with a decimal component.","price = 19.95","What type is 5.0?"],["Booleans","bool has exactly two values: True and False.","is_open = True","Are boolean literals capitalized?"],["Check a type","Use type() when inspecting values while learning or debugging.","type('hello')","What does type(False) return?"],["Convert types","int(), float() and str() convert compatible values.","int('42')","Can int('forty') be converted?"],["Type mismatch","Python does not automatically add a number to a string.","'Age: ' + str(21)","How can you combine text and a number?"],["Numeric versus text","The values 10 and '10' look similar but behave differently.","10 + 2\n'10' + '2'","What does each expression produce?"],["None","None represents the absence of a value, not zero or empty text.","result = None","Is None the same as False?"],["Boolean conversion","bool() follows truthiness rules for common values.","bool('')\nbool(0)","Which of these is False?"],["Choose the right type","Use text for labels, numbers for calculation, and bool for state.","quantity = 3\nin_stock = True","Choose a type for a person's name."],["Mini challenge","Store product name, price, quantity and availability.","product = 'Notebook'\nprice = 25.0","Calculate the total using the correct types."]])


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
        self.extended_chapters([["Addition and subtraction","Arithmetic operators calculate numeric results.","12 + 5\n12 - 5","What is 12 minus 5?"],["Multiplication and division","* multiplies; / produces a floating-point result.","6 * 4\n7 / 2","What does 7 / 2 return?"],["Floor division and remainder","// gives the floor quotient; % gives the remainder.","17 // 5\n17 % 5","What remainder is left after 17 ÷ 5?"],["Exponentiation","** raises a value to a power.","2 ** 3","What is 2 cubed?"],["Operator precedence","Multiplication happens before addition unless parentheses change order.","2 + 3 * 4","How can you force addition first?"],["Comparison operators","Comparisons produce True or False.","8 >= 8\n3 != 3","What is the result of 3 != 3?"],["Logical and","and is True only when both conditions are true.","age >= 18 and has_id","What if has_id is False?"],["Logical or","or is True when at least one condition is true.","is_weekend or is_holiday","When is this expression True?"],["Logical not","not reverses a boolean result.","not is_open","If is_open is True, what is not is_open?"],["Assignment shortcut","Augmented assignment updates a variable in place.","score += 2","Rewrite score = score + 2."],["Avoid chained confusion","Use parentheses to make complex expressions easy to read.","(a > 2) and (b < 9)","Why add parentheses to a long condition?"],["Mini challenge","Calculate a subtotal and test whether it reaches a target.","subtotal = 4 * 15\nsubtotal >= 50","What boolean result do you expect?"]])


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
        self.extended_chapters([["Quotes and string values","Single and double quotes both create strings.","message = 'Hello'","Are the quote marks part of message?"],["Concatenate text","The + operator joins strings together.","'Hello' + ' ' + 'Python'","What space is needed between words?"],["Repeat a string","Multiplication repeats a string a number of times.","'ha' * 3","What does 'ha' * 3 produce?"],["String length","len() returns the number of characters in a string.","len('Python')","How many characters are in Python?"],["Indexing","Strings use zero-based indexes; index 0 is the first character.","word = 'Python'\nword[0]","Which character is at index 2?"],["Negative indexes","-1 refers to the final character.","word[-1]","What does word[-1] return?"],["Slicing","A slice includes the start index and excludes the end index.","word[0:3]","Which three letters are returned?"],["Useful methods","lower(), upper() and strip() return transformed strings.","'  Hi  '.strip()","What whitespace does strip remove?"],["f-strings","Insert values into text with expressions inside braces.","f'Hello, {name}'","How do you include a variable in a sentence?"],["Escape characters","Backslash introduces special characters such as newline.","'one\\ntwo'","What does \\n do?"],["Strings are immutable","A string method returns a new string; it does not edit the original.","word = word.upper()","Why assign the result back?"],["Mini challenge","Create a greeting using a name and format it neatly.","name = 'Ava'\ngreeting = f'Hi, {name}!'","Write a greeting for a different name."]])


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
        self.extended_chapters([["A condition is an expression","The if statement runs its block when the condition is True.","if score >= 50:","What happens when score is 49?"],["Indentation defines the block","Statements under if must be consistently indented.","if ready:\n    print('Go')","Which line belongs to the if block?"],["else provides an alternative","else runs when the if condition is False.","if raining:\n    stay_in()\nelse:\n    go_out()","Which path runs when raining is False?"],["elif checks another case","Use elif to test additional conditions in sequence.","if mark >= 80:\n    grade = 'A'\nelif mark >= 60:\n    grade = 'B'","Which grade applies to mark 70?"],["Order conditions carefully","Test the most specific or highest threshold first.","if mark >= 80:\n    ...","Why would >= 50 first catch an 85?"],["Combine conditions","and, or and not combine boolean expressions.","age >= 18 and has_id","What must both be true?"],["Nested decisions","An if can appear inside another if, but avoid unnecessary nesting.","if logged_in:\n    if is_admin:\n        ...","What does the inner check depend on?"],["Membership checks","in tests whether a value appears in a sequence.","'a' in 'cat'","Is 'z' in 'cat'?"],["Compare safely","Use == for equality and = for assignment.","password == saved_password","Which symbol compares two values?"],["Truthiness","Empty strings, zero and empty collections are false-like.","if username:","What happens if username is empty?"],["Decision table","List possible inputs and outcomes before writing branches.","pass: mark >= 50","What boundary value should you test?"],["Mini challenge","Classify a mark as pass/fail and handle invalid marks.","if 0 <= mark <= 100:","What should happen for mark 120?"]])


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
        self.extended_chapters([["Why use a loop?","Loops repeat a block without copying the same statements.","for item in items:","What work would repetition simplify?"],["for loops","A for loop visits each item in an iterable.","for name in names:\n    print(name)","How many times for three names?"],["range stop is exclusive","range(1, 4) produces 1, 2 and 3.","list(range(1, 4))","Why is 4 not included?"],["Choose a range","range(start, stop, step) controls the sequence.","range(0, 10, 2)","Which even numbers are produced?"],["while loops","A while loop continues as long as its condition stays True.","while count < 3:","What must eventually change?"],["Avoid infinite loops","Update the condition's variables so the loop can end.","count += 1","What if count never changes?"],["break","break exits the nearest loop immediately.","if number == 5:\n    break","When does iteration stop?"],["continue","continue skips to the next iteration.","if number % 2 == 0:\n    continue","Which values might be skipped?"],["Accumulate a total","Start with an initial value and add each item.","total = 0\ntotal += price","Why initialize total before looping?"],["Loop through strings","A string is iterable one character at a time.","for letter in 'cat':","What is the sequence of letters?"],["Nested loops","An inner loop runs for each outer-loop iteration.","for row in rows:\n    for cell in row:","How many inner runs for 2×3?"],["Mini challenge","Sum a list of prices and print the final total.","prices = [10, 15, 20]","What total should the loop calculate?"]])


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
        self.extended_chapters([["Why define a function?","Functions package instructions so they can be reused.","def greet():","What keyword starts a function definition?"],["Parameters and arguments","A parameter names an input; an argument is the value passed.","def greet(name):","What is name in the definition?"],["Call a function","Use its name followed by parentheses to run it.","greet('Ava')","What value is passed as the argument?"],["return sends a result","return gives a value back to the caller.","return total","How is return different from print?"],["Local variables","Variables created inside a function are local by default.","def calc():\n    result = 3","Can outside code directly use result?"],["Default parameters","A default value is used when that argument is omitted.","def greet(name='friend'):","What happens if greet() is called?"],["Keyword arguments","Specify parameter names to make calls clearer.","greet(name='Ava')","Why might keyword arguments improve readability?"],["Multiple parameters","Separate parameters with commas and pass matching values.","def add(a, b):\n    return a + b","What does add(2, 3) return?"],["Docstrings","A short docstring explains a function's purpose.","def area(w, h):\n    '''Return rectangle area.'''","What should a useful docstring describe?"],["Reusable logic","Call a helper function instead of repeating calculations.","def tax(amount):\n    return amount * 0.15","Where could you reuse tax()?"],["Test edge cases","Check zero, empty input and unexpected values.","add(0, 0)","What boundary case would you test?"],["Mini challenge","Write a function that returns the total price with tax.","def total(price, rate):","What should the function return?"]])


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
        self.extended_chapters([["Create a list","Square brackets hold an ordered collection of values.","fruits = ['apple', 'pear']","How many items are in fruits?"],["Zero-based indexing","The first element is index 0; the second is index 1.","fruits[1]","Which item is at index 1?"],["Negative indexing","-1 accesses the last element in a list.","fruits[-1]","What does fruits[-1] return?"],["Update an item","Assign to an index to replace that element.","fruits[0] = 'mango'","Which value changes?"],["Append an item","append() adds one item at the end.","fruits.append('kiwi')","Where does kiwi appear?"],["Insert and remove","insert() adds at an index; remove() deletes by value.","fruits.insert(1, 'plum')","What does insert's first argument mean?"],["Pop returns an item","pop() removes and returns an item, defaulting to the last.","last = fruits.pop()","How could you store the removed value?"],["List length","len() returns the number of elements.","len(fruits)","Does len count indexes or items?"],["Membership","in checks whether an element is present.","'pear' in fruits","What boolean result is expected?"],["Loop over items","A for loop can visit each element in order.","for fruit in fruits:","What is fruit on each iteration?"],["Slicing lists","Slicing creates a new list containing a range of elements.","fruits[0:2]","Is index 2 included?"],["Mini challenge","Build a shopping list, add an item, then print each item.","items = ['milk', 'bread']","Which methods and loop will you use?"]])
