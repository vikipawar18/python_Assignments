# mymod.py
def countname(filename):
    f = open(filename, "r")
    text = f.read()
    print("Number of characters",len(text))

def countlines(filename):
    f = open(filename, "r")
    text = f.readlines()
    print("Number of lines: ", len(text))

def test(filename):
    countlines(filename)
    countname(filename)


