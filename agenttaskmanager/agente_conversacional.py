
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


def processar_mensagem(mensagem):
    mensagem = mensagem.lower()
    tarefas = carregar_tarefas()

    if any(p in mensagem for p in ["listar", "mostrar", "minhas tarefas"]):
        if not tarefas:
            return "Você não possui tarefas cadastradas."

        return "\n".join(
            f"{i + 1}. {t['nome']} - {t['status']}"
            for i, t in enumerate(tarefas)
        )

    if "adicionar" in mensagem or "nova tarefa" in mensagem:
        nome = input("Qual é o nome da tarefa? ")
        descricao = input("Qual é a descrição? ")

        tarefas.append({
            "nome": nome,
            "descricao": descricao,
            "data": date.today().isoformat(),
            "status": "A Fazer"
        })

        salvar_tarefas(tarefas)
        return f"Tarefa '{nome}' adicionada!"

    if any(p in mensagem for p in ["concluí", "concluída", "finalizei"]):
        for tarefa in tarefas:
            if tarefa["nome"].lower() in mensagem:
                tarefa["status"] = "Concluído"
                salvar_tarefas(tarefas)
                return f"Tarefa '{tarefa['nome']}' concluída!"

        return "Não consegui identificar qual tarefa foi concluída."

    if "remover" in mensagem or "excluir" in mensagem:
        for i, tarefa in enumerate(tarefas):
            if tarefa["nome"].lower() in mensagem:
                tarefas.pop(i)
                salvar_tarefas(tarefas)
                return f"Tarefa '{tarefa['nome']}' removida!"

        return "Não encontrei a tarefa para remover."

    return "Não entendi. Você pode adicionar, listar, concluir ou remover tarefas."


def iniciar():
    print(f"AGENTE CONVERSACIONAL - {date.today():%d/%m/%Y}")
    print("Digite 'sair' para encerrar.")

    while True:
        mensagem = input("\nVocê: ")

        if mensagem.lower() == "sair":
            print("Agente encerrado.")
            break

        resposta = processar_mensagem(mensagem)
        print(f"\nAgente: {resposta}")


if __name__ == "__main__":
    iniciar()
