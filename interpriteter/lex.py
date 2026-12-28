import re 
from .keywords import KEYWORDS


NUMBER = r"(\d+)"
STRING = r'"([^"]*)"' 
WORD = r"([A-Za-z_]\w*)"
OPERATION = r"(==|!=|<=|>=|[-+*/%()<>={},])"

TOKEN = re.compile(rf"\s*(?:{NUMBER}|{STRING}|{WORD}|{OPERATION})")

def lex(source_code):
    source_code = re.sub("#.*", "", source_code)

    tokens = []
    current_position = 0

    while source_code[current_position:].strip():
        match = TOKEN.match(source_code, current_position)
        
        number, string, word, operation = match.groups()
        print(match.groups())
        
        current_position = match.end()

    return tokens
