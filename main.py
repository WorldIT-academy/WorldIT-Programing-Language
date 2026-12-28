import sys
from interpriteter.lex import lex

def main():
    print(sys.argv)
    
    if len(sys.argv) != 2:
        print("Передано забагато параметрів")
        return 1

    filename = "test.wit"
    
    if not sys.argv[1].lower().endswith(".wit"):
        print("Файл має не те розширення")
        return 1

    try:
        with open(filename, encoding = "utf-8-sig") as file:
            source_code = file.read()
        
        tokens = lex(source_code)
        print(tokens)
    except Exception as error:
        print(error)
        
    return 0
    
if __name__ == "__main__":
    sys.exit(main())