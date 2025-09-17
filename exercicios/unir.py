
equipe_a = {"planejar reunião", "revisar documento", "testar sistema"} 

equipe_b = {"testar sistema", "implementar funcionalidade", "corrigir bug"} 


tarefas_unidas = equipe_a.union(equipe_b)

tarefa_remover = input("Digite a tarefa que deseja remover: ")

if tarefa_remover in tarefas_unidas:
    tarefas_unidas.remove(tarefa_remover)

print("Tarefas unidas após remoção:", tarefas_unidas)