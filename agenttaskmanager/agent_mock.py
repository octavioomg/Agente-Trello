
import json
from datetime import date
from pathlib import Path

ARQUIVO = Path(__file__).parent / "tarefas.json"


def carregar_tarefas():
    if ARQUIVO.exists():
        return json.loads(ARQUIVO.read_text(encoding="utf-8"))
    return []


def salvar_tarefas(tarefas):
    ARQUIVO.write_text(
        json.dumps(tarefas, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )


def adicionar_tarefa(nome, descricao):
    tarefas = carregar_tarefas()

    tarefas.append({
        "nome": nome,
        "descricao": descricao,
        "data": date.today().isoformat(),
        "status": "A Fazer"
    })

    salvar_tarefas(tarefas)
    print(f"Tarefa criada: {nome}")


def listar_tarefas():
    tarefas = carregar_tarefas()

    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    for i, tarefa in enumerate(tarefas, 1):
        print(f"\n{i}. {tarefa['nome']}")
        print(f"Descrição: {tarefa['descricao']}")
        print(f"Data: {tarefa['data']}")
        print(f"Status: {tarefa['status']}")


def mudar_status(indice, status):
    tarefas = carregar_tarefas()

    if 0 <= indice < len(tarefas):
        tarefas[indice]["status"] = status
        salvar_tarefas(tarefas)
        print("Status atualizado!")
    else:
        print("Tarefa não encontrada.")


def remover_tarefa(indice):
    tarefas = carregar_tarefas()

    if 0 <= indice < len(tarefas):
        removida = tarefas.pop(indice)
        salvar_tarefas(tarefas)
        print(f"Tarefa removida: {removida['nome']}")
    else:
        print("Tarefa não encontrada.")


def iniciar():
    print(f"AGENTE DE TAREFAS - {date.today():%d/%m/%Y}")

    while True:
        print("\n1 - Adicionar tarefa")
        print("2 - Listar tarefas")
        print("3 - Alterar status")
        print("4 - Remover tarefa")
        print("0 - Sair")

        opcao = input("\nEscolha: ")

        if opcao == "1":
            nome = input("Nome: ")
            descricao = input("Descrição: ")
            adicionar_tarefa(nome, descricao)

        elif opcao == "2":
            listar_tarefas()

        elif opcao == "3":
            listar_tarefas()
            indice = int(input("\nNúmero da tarefa: ")) - 1
            print("1 - A Fazer")
            print("2 - Em andamento")
            print("3 - Concluído")

            escolha = input("Novo status: ")
            status = {
                "1": "A Fazer",
                "2": "Em andamento",
                "3": "Concluído"
            }.get(escolha)

            if status:
                mudar_status(indice, status)
            else:
                print("Status inválido.")

        elif opcao == "4":
            listar_tarefas()
            indice = int(input("\nNúmero da tarefa: ")) - 1
            remover_tarefa(indice)

        elif opcao == "0":
            print("Agente encerrado.")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    iniciar()
