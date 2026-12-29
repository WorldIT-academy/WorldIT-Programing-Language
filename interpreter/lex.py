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
    
        if not match:
            raise SyntaxError(f"Помилка у синтаксисі {source_code[current_position:].strip()[:15]}")
        
        number, string, word, operation = match.groups()
        # print(match.groups())
        
        if number:
            tokens.append(("num", int(number)))     
        elif string is not None:
            tokens.append(("str", string))
        elif word:
            if word in KEYWORDS:
                tokens.append(("kw", word))
            else:
                tokens.append(("name", word))
        else:
            tokens.append(("op", operation))
        
        current_position = match.end()

    return tokens