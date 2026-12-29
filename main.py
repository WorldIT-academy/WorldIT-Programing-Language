import sys
from interpreter.lex import lex

def main():
    print(sys.argv)
    
    if len(sys.argv) != 2:
        print("Передано забагато параметрів")
        return 1

    file_name = sys.argv[1]
    
    if not file_name.lower().endswith(".wit"):
        print("Файл має не те розширення")
        return 1

    try:
        with open(file_name, encoding = "utf-8-sig") as file:
            source_code = file.read()
    except FileNotFoundError as error:
        print(error)
        return 1
    except Exception as error:
        print(error)
        return 1

    
    try: 
        tokens = lex(source_code)
        print(tokens)
    except SyntaxError as error:
        print(error)
        return 1
    except Exception as error:
        print(error)
        return 1
        
    return 0
    
if __name__ == "__main__":
    sys.exit(main())