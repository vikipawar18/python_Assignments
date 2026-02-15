def countLines(name):

    with open(name, "r") as f:

        lines = f.readlines()

        return len(lines)
    
def countChars(name):

    with open (name, "r") as f:

        con  = f.read()

        return len(con)

def test(name):

    lines =  countLines(name)

    print("number of lines in file :",lines)

    characters = countChars(name)

    print("number of character in file is : ", characters)

test("count_Lines_And_Character.txt")
