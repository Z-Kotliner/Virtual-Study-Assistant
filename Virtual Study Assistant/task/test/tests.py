from gzip import WRITE

from hstest import StageTest, dynamic_test, TestedProgram
from hstest import WrongAnswer, TestPassed

class VirtualStudyAssistantTest(StageTest):

    @dynamic_test
    def test_single_subject(self):
        # Launch the program
        program = TestedProgram()
        output = program.start()

        if "Enter subject name:" not in output:
            raise WrongAnswer("Your input function should include 'Enter subject name:' string")

        output = program.execute("Math")
        if "Enter time allocated for" not in output:
            raise WrongAnswer("Your input function should include 'Enter time allocated for {subject}:' string")

        if "Enter time allocated for Math" not in output:
            raise WrongAnswer("Your input function should include 'Enter time allocated for {subject}:' string")

        output = program.execute("90")
        if "Enter subject name:" not in output:
            raise WrongAnswer("Your input should ask about next subject")

        program.execute('')

        raise TestPassed('Congrats!')

    @dynamic_test
    def test_multiple_subjects(self):
        # Launch the program
        program = TestedProgram()
        output = program.start()

        if "Enter subject name:" not in output:
            raise WrongAnswer("Your input function should include 'Enter subject name:' string")

        output = program.execute("Math")
        if "Enter time allocated for Math" not in output:
            raise WrongAnswer("Your input function should include 'Enter time allocated for {subject}:' string")

        output = program.execute("90")
        if "Enter subject name:" not in output:
            raise WrongAnswer("Your input should ask about next subject")

        output = program.execute("Science")
        if "Enter time allocated for Science" not in output:
            raise WrongAnswer("Your input function should include 'Enter time allocated for {subject}:' string")

        output = program.execute("120")
        if "Enter subject name:" not in output:
            raise WrongAnswer("Your input should ask about next subject")

        program.execute('')

        raise TestPassed('Congrats!')

    @dynamic_test
    def test_empty_input(self):
        # Launch the program
        program = TestedProgram()
        output = program.start()

        if "Enter subject name:" not in output:
            raise WrongAnswer("Your input function should include 'Enter subject name for {subject}:' string")

        output = program.execute("")
        if len(output):
            raise WrongAnswer("The program should output nothing for no input.")

        raise TestPassed('Congrats!')

    @dynamic_test
    def test_wrong_input_type(self):
        # Launch the program
        program = TestedProgram()
        output = program.start()

        if "Enter subject name:" not in output:
            raise WrongAnswer("Your input function should include 'Enter subject name for {subject}:' string")

        output = program.execute("Math")
        if "Enter time allocated for Math:" not in output:
            raise WrongAnswer("Your input function should include 'Enter time allocated:' string")

        output = program.execute("qwerty")
        if "Enter time allocated for Math" not in output:
            raise WrongAnswer("Your input function should ask study time again if passed value is not digit")

        program.execute("")
        raise TestPassed()

    @dynamic_test
    def test_negative_time(self):
        # Launch the program
        program = TestedProgram()
        output = program.start()

        if "Enter subject name:" not in output:
            raise WrongAnswer("Your input function should include 'Enter subject name:' string")

        output = program.execute("Math")
        if "Enter time allocated for Math:" not in output:
            raise WrongAnswer("Your input function should include 'Enter time allocated for {subject}:' string")

        output = program.execute("-10")
        if "Enter time allocated for Math:" not in output:
            raise WrongAnswer("Your input function should ask study time again if passed value is not a positive digit")

        program.execute("")
        raise TestPassed()