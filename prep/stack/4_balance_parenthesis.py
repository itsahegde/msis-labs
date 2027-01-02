class Match:
    def __init__(self):
        self.data = []

    def balance(self, str_inp):
        mapper = {'(':')', '{':'}', '[':']'}
        for i in str_inp:
            if i in mapper:
                self.data.append(i)
            else:
                if not self.data:
                    print("Invalid string")
                    return
                top = self.data.pop()
                if mapper[top]!=i:
                    print("Invalid string")
                    return
        if self.data:
            print("Invalid String")
            return
        print("Valid String")

m = Match()
inp = input("Enter string to check")
m.balance(inp)
