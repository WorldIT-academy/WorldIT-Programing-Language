from .keywords import (
    VAL,
    IF,
    ELSE,
    FOREACH,
    FUNC,
    RETURN,
    TRUE,
    FALSE,
)

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.current_position = 0

    def pick(self):
        if self.current_position < len(self.tokens):
            return self.tokens[self.current_position]

        return ("eof", None)

    def next(self):
        current_token = self.pick()
        self.current_position += 1

        return current_token
    
    def check(self, token_type, token_value):
        return self.pick() == (token_type, token_value)

    def expect(self, token_value):
        if self.next() != ("op", token_value):
            raise SyntaxError("Помилка у синтаксисі: {}")
    