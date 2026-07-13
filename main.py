import skills

user_name=input("what's your name: ")


while True:
    a=input("Type something: ")
    if(a.lower()=='hello'):
        skills.greet(user_name)
    elif(a.lower()=='time'):
        skills.tell_time()
    elif(a.lower()=='search'):
        query=input("what do you want to search: ")
        skills.web_search(query)
    elif(a.lower()=='note'):
        note=input("what do you want to add in notes? ")
        skills.save_note(note)
    elif(a.lower()=='shownotes'):
        skills.read_notes()
    elif(a.lower() =='bye'):
        skills.bye()
        break

    else:
       print("i don't understand anything")


