import datetime
import webbrowser


def web_search(query):
    b="https://www.google.com/search?q=" + query
    webbrowser.open(b)
def tell_time():
    now=datetime.datetime.now()
    current_time=now.strftime("%H:%M:%S")
    print(current_time)
def greet(user_name):
    print(f"hello, {user_name}!")
def bye():
    print("Goodbye!")
def save_note(note):
    file=open("notes.txt",'a')
    file.write(f"{note} \n")
    file.close()
def read_notes():
    file=open("notes.txt",'r')
    print(file.read())
    file.close()
