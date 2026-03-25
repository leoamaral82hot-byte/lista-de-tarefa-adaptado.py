#lista de tarefas para adicionar
#adicionar cores para as tarefas e um botao para adicionar tarefas e remover tarefas

import tkinter as tk

root = tk.Tk()
root.title("Lista de Tarefas")
root.geometry("500x400")

tk.Label(root, text="Lista de Tarefas", font=("Arial", 20)).pack(pady=10)

tarefas = []

def adicionar_tarefa():
    tarefa = tarefa_entry.get()
    tarefas.append(tarefa)
    tarefa_entry.delete(0, tk.END)
    atualizar_lista()

def remover_tarefa():
    tarefa_selecionada = tarefa_listbox.curselection()
    if tarefa_selecionada:
        tarefas.pop(tarefa_selecionada[0])
        atualizar_lista()

def atualizar_lista():
    tarefa_listbox.delete(0, tk.END)
    for tarefa in tarefas:
        tarefa_listbox.insert(tk.END, tarefa)

tk.Label(root, text="Adicionar Tarefa:").pack()
tarefa_entry = tk.Entry(root)
tarefa_entry.pack()

tk.Button(root, text="Adicionar", command=adicionar_tarefa).pack()

tk.Label(root, text="Tarefas:").pack()
tarefa_listbox = tk.Listbox(root)
tarefa_listbox.pack()

tk.Button(root, text="Remover", command=remover_tarefa).pack()

atualizar_lista()

root.mainloop()
