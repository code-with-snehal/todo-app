import streamlit as st

st.title("=====To-Do List=====")

# File se tasks load karo
if 'tasks' not in st.session_state:
    try:
        with open("tasks.txt", "r") as f:
            st.session_state.tasks = [line.strip() for line in f.readlines() if line.strip()]
    except FileNotFoundError:
        st.session_state.tasks = []

def save_tasks():
    with open("tasks.txt", "w") as f:
        for task in st.session_state.tasks:
            f.write(task + "\n")

# 1. Add Task
st.subheader("1. Add Task")
new_task = st.text_input("Naya Task:")
if st.button("Add Karo"):
    if new_task:
        st.session_state.tasks.append(new_task)
        save_tasks()
        st.success(f"'{new_task}' add ho gaya")
        st.rerun()

# 2. View Tasks
st.subheader("2. View Tasks")
if st.session_state.tasks:
    for i, t in enumerate(st.session_state.tasks, 1):
        st.write(f"{i}. {t}")
else:
    st.write("Koi task nahi hai")

# 3. Delete Task
st.subheader("3. Delete Task")
if st.session_state.tasks:
    task_to_delete = st.selectbox("Kaunsa delete karna?", st.session_state.tasks)
    if st.button("Delete Karo"):
        st.session_state.tasks.remove(task_to_delete)
        save_tasks()
        st.warning("Delete ho gaya")
        st.rerun()

# 4. Edit Task
st.subheader("4. Edit Task")
if st.session_state.tasks:
    task_to_edit = st.selectbox("Kaunsa edit karna?", st.session_state.tasks, key="edit_select")
    edited_task = st.text_input("Naya naam likh:", value=task_to_edit, key="edit_input")
    if st.button("Edit Karo"):
        index = st.session_state.tasks.index(task_to_edit)
        st.session_state.tasks[index] = edited_task
        save_tasks()
        st.success("Edit ho gaya")
        st.rerun()