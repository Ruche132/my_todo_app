filepath = "todos.txt"

def get_todos(filepath= filepath):
    #""" Read a text file and return the list of to_do items.
    #"""
    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local
#print(help(get_todos))

def write_todos(todos_arg,filepath=filepath):
   # """write the to_do items list in the text file"""
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)


if __name__ =="__main__":
       print(get_todos())