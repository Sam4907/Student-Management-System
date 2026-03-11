import sys

class Student:
    def __init__(self, name, num, sub1, sub2):
        self.name=name
        self.num=num
        self.sub1=sub1
        self.sub2=sub2

    @classmethod
    def stinfo(cls):
        return cls(
            input("Name: "),
            int(input("Roll Number: ")),
            input("Marks1: "),
            input("Marks2: "),
        )


    def __str__(self):
        return(f"*************\nName: {self.name}\nRoll Number: {self.num}\nMarks1: {self.sub1}\nMarks2: {self.sub2}\n*************")

dict=[]
tasks=["Search", "Assign", "Delete", "Update"]


def main():
    while True:
        try:
            task=input("What would you like to do today? ").title()
            if task in tasks:
                check(task)
                break
            else:
                raise ValueError
        except ValueError:
            print("Try again!")

def assign():
    n=int(input("How many students do you wish to assign? "))
    i=1
    while i<=n:
        dict.append(Student.stinfo())
        i=i+1
    vdtr=input("Would you like to view the results? ").title()
    if vdtr=="Yes":
        for st in dict:
            print(st)
        next=input("What would you like to do next? ").title()
    else:
        next=input("What would you like to do next? ").title()
    check(next)

def search():
    if len(dict)==0:
            rep=input("Sorry! No students assigned yet. Please assign first. Would you like to assign now? ").title()
            if rep=="Yes":
                assign()
            else:
                sys.exit

    else:
        pass

def check(mj):
    if mj=="Assign":
        assign()

    if mj=="Search":
        search()
        n=int(input("What's the roll number? "))
        m=len(dict)
        for i in range(len(dict)):
            if(dict[i].num == n):
                print(f"Found: {dict[i].name}")
                ch=input("Would you like to view the report? ").title()
                if ch=="Yes":
                    print(dict[i])
                else:
                    pass
        lk=input("What would you like to do next? ").title()
        check(lk)

    if mj=="Update":
        search()
        n=int(input("What's the roll number? "))
        m=len(dict)
        for i in range(len(dict)):
            if(dict[i].num == n):
                print(f"Found: {dict[i].name}")
                ch=input("Would you like to view the report? ").title()
                if ch=="Yes":
                    print(dict[i])
                else:
                    pass
                lk=input("What would you like to change? ").title()
                if lk=="Name":
                    ty=input("What is the new name? ").title()
                    dict[i].name=ty
                    print(dict[i])
                elif lk=="Roll Number":
                    ty=input("What is the new number? ").title()
                    dict[i].num=ty
                    print(dict[i])
                elif lk=="Marks1":
                    ty=input("What is the new score? ").title()
                    dict[i].sub1=ty
                    print(dict[i])
                else:
                    ty=input("What is the new score? ").title()
                    dict[i].sub2=ty
                    print(dict[i])
                fr=input("What would you like to do next? ").title()
                check(fr)


    if mj=="Delete":
        search()
        n=int(input("What's the roll number? "))
        m=len(dict)
        for i in range(len(dict)):
            if(dict[i].num == n):
                print(f"Found: {dict[i].name}")
                ch=input("Would you like to view the report? ").title()
                if ch=="Yes":
                    print(dict[i])
                    dict.remove(dict[i])
                    for st in dict:
                        print(st)
                else:
                    dict.remove(dict[i])
                    for st in dict:
                        print(st)

main()
