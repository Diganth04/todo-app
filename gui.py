import functions
import FreeSimpleGUI as sg
import time
import os

if not os.path.exists("todos.txt"):
    with open("todos.txt","w") as file:
        pass

sg.theme("DarkGreen")

clock=sg.Text('',key='clock')
label=sg.Text("Type in a to-do")
input_box=sg.InputText(tooltip="Enter to-do",key="Todo")
add_button=sg.Button("Add")
list_box=sg.Listbox(values=functions.get_todos(),key='todos',
                    enable_events=True, size=[45,10])
edit_button=sg.Button("Edit")

complete_button=sg.Button("Complete")

exit_button=sg.Button("Exit")

window = sg.Window('My to-do app',
                   layout=[[clock],
                            [label],
                           [input_box,add_button],
                           [list_box,edit_button,complete_button],
                           [exit_button]],
                   font=('Helvetica',20))

while True:
    event,values=window.read(timeout=500)
    if event == sg.WIN_CLOSED:
        break

    window['clock'].update(value=time.strftime("%a, %d %B %r"))
    match event:
        case "Add":
            todos=functions.get_todos()
            new_todo=values["Todo"] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
            window["todos"].update(values=todos)

        case "Edit":
            try:
                todo_to_edit=values["todos"][0]
                new_todo=values["Todo"]+"\n"
                todos=functions.get_todos()
                todos_to_edit_index=todos.index(todo_to_edit)
                todos[todos_to_edit_index]=new_todo
                functions.write_todos(todos)
                window["todos"].update(values=todos)
                window["Todo"].update(value="")
            except IndexError:
                sg.popup("Please enter a value",font=('Helvetica',20))

        case 'todos':
            window["Todo"].update(value=values['todos'][0])

        case 'Complete':
            try:
                todo_to_complete=values['todos'][0]
                todos=functions.get_todos()
                todos.remove(todo_to_complete)
                functions.write_todos(todos)
                window['todos'].update(values=todos)
                window['Todo'].update(value=" ")
            except IndexError:
                sg.popup("Please enter a value",font=('Helvetica',20))
        case 'Exit':
            break

window.close()
