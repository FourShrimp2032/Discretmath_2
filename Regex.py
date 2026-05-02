from __future__ import annotations
from abc import ABC, abstractmethod

class State(ABC):
    def __init__(self) -> None:
        self.next_states: list[State] = []

    @abstractmethod
    def check_self(self, char: str) -> bool:

        """
        Checks whether occurred character is handled by current state.
        """
        pass
    def check_next(self, next_char: str) -> State:
        for state in self.next_states:
            if state.check_self(next_char):
                return state

        raise NotImplementedError("rejected string")

class StartState(State):
    def __init__(self):
        super().__init__()

    def check_self(self, char: str) -> bool:
        return True

class TerminationState(State):
    def __init__(self):
        super().__init__()

    def check_self(self, char: str) -> bool:
        return char == ""

class DotState(State):
    """
    State for . character.
    Any single character is accepted.
    """
    def __init__(self):
        super().__init__()

    def check_self(self, char: str) -> bool:
        return len(char) == 1

class AsciiState(State):
    """
    State for alphabet letters or numbers.
    """
    def __init__(self, symbol: str) -> None:
        super().__init__()
        if not (symbol.isascii() and symbol.isalnum()):
            raise AttributeError("Only ASCII letters and digits are supported")

        self.curr_sym = symbol

    def check_self(self, curr_char: str) -> bool:
        return curr_char == self.curr_sym

class StarState(State):
    """
    State for * operator.
    Means: previous state can appear zero or more times.
    """

    def __init__(self, checking_state: State):
        super().__init__()
        self.checking_state = checking_state

    def check_self(self, char: str) -> bool:
        return self.checking_state.check_self(char)

class PlusState(State):
    """
    State for + operator.
    Means: previous state must appear one or more times.
    """

    def __init__(self, checking_state: State):
        super().__init__()
        self.checking_state = checking_state

    def check_self(self, char: str) -> bool:
        return self.checking_state.check_self(char)

class RegexFSM:
    def __init__(self, regex_expr: str) -> None:
        self.start_state = StartState()
        self.termination_state = TerminationState()
        self.states: list[State] = []

        for char in regex_expr:
            self.__init_next_state(char)

        self.__connect_states()

    def __init_next_state(self, next_token: str) -> None:
        if next_token == ".":
            self.states.append(DotState())

        elif next_token == "*":
            if not self.states:
                raise AttributeError("* cannot be the first character")

            previous_state = self.states.pop()

            if isinstance(previous_state, (StarState, PlusState)):
                raise AttributeError("Two operators in a row are not supported")

            self.states.append(StarState(previous_state))

        elif next_token == "+":
            if not self.states:
                raise AttributeError("+ cannot be the first character")

            previous_state = self.states.pop()

            if isinstance(previous_state, (StarState, PlusState)):
                raise AttributeError("Two operators in a row are not supported")

            self.states.append(PlusState(previous_state))

        elif next_token.isascii() and next_token.isalnum():
            self.states.append(AsciiState(next_token))

        else:
            raise AttributeError("Character is not supported")

    def __connect_states(self) -> None:

        """
        Connects states mostly for the State pattern structure.
        The actual checking is done by recursive matching below.
        """

        if not self.states:
            self.start_state.next_states.append(self.termination_state)
            return

        self.start_state.next_states.append(self.states[0])
        for i in range(len(self.states) - 1):
            self.states[i].next_states.append(self.states[i + 1])

        self.states[-1].next_states.append(self.termination_state)

    def check_string(self, string: str) -> bool:
        def match(string_index: int, state_index: int) -> bool:
            if state_index == len(self.states):
                return string_index == len(string)

            current_state = self.states[state_index]

            if isinstance(current_state, StarState):
                if match(string_index, state_index + 1):
                    return True
                if (
                    string_index < len(string)
                    and current_state.check_self(string[string_index])
                ):
                    return match(string_index + 1, state_index)
                return False

            if isinstance(current_state, PlusState):
                if (
                    string_index < len(string)
                    and current_state.check_self(string[string_index])
                ):
                    return (
                        match(string_index + 1, state_index)
                        or match(string_index + 1, state_index + 1)
                    )
                return False
            if (
                string_index < len(string)
                and current_state.check_self(string[string_index])
            ):
                return match(string_index + 1, state_index + 1)
            return False
        return match(0, 0)

if __name__ == "__main__":
    REGEX_PATTERN = "a*4.+hi"
    regex_compiled = RegexFSM(REGEX_PATTERN)
    print(regex_compiled.check_string("aaaaaa4uhi"))  # True
    print(regex_compiled.check_string("4uhi"))        # True
    print(regex_compiled.check_string("meow"))        # False
    print(regex_compiled.check_string("4hi"))         # False, because .+ needs at least one char
    print(regex_compiled.check_string("aaa4xyzhi"))   # True
    print(regex_compiled.check_string("aaa4hi"))      # False
