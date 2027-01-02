class stack:
    def __init__(self):
        self.data = []

    def isempty(self):
        return len(self.data) == 0
    
    def push(self, ele):
        self.data.append(ele)

    def pop(self):
        if self.isempty():
            return -1
        return self.data.pop()

def reverse(in_file, out_file):
    s = stack()
    with open(in_file, mode="r") as f:
        for line in f:
            s.push(line.rstrip('\n'))

    with open(out_file, mode="w") as f:
        while not s.isempty():
            f.write(s.pop()+'\n')

def reversechars(in_file, out_file):
    s = stack()
    with open(in_file, mode="r") as f:
        for line in f:
            for char in line:
                s.push(char.rstrip('\n'))

    with open(out_file, mode="w") as f:
        while not s.isempty():
            f.write(s.pop())

in_file = r'D:\msis-labs\msis-labs\prep\stack\file.txt'
out_file = r'D:\msis-labs\msis-labs\prep\stack\outfile.txt'
reversechars(in_file, out_file)
print("File saved.")


        
                
