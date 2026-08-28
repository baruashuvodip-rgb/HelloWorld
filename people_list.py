import person 

people = []

morepeople = True

while (morepeople):
    you = person.person()
    you.getName()
    print("Nice to meet you,",you.firstname,you.lastname,"\b!")
    people.append(you)
    if (input("Are there more people? (y/n) ") == "n"):
        morepeople = False

print("It was nice meeting you,",people[0].firstname,people[0].lastname,"\b, as well as your",len(people)-1,"friends.")