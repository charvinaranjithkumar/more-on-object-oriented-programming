class IOString():
    def __init__(self):
        self.str=""
    def get_string(self):
        self.str=input("Enter a word: ")
    def print_string(self):
        print("The result you've got is: ",self.str.upper())
str=IOString()
str.get_string()
str.print_string()