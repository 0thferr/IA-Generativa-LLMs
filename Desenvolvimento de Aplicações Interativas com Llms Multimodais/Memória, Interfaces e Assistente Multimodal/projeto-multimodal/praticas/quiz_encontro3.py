"""Entrega do Encontro 3: identificação, Trabalho Orientado, quiz e reflexão sobre a interface.

Preencha os campos abaixo e rode:
    python praticas/quiz_encontro3.py
As perguntas estão em praticas/QUIZ3.md.
"""

ALUNO = "Thaís da Silva Ferreira"
MATRICULA = ""        # opcional

# Trabalho Orientado: o tema (pode ter mudado desde o Encontro 2) e a interface que você imagina.
TEMA_TRABALHO = (
    "Assistente multimodal para conferência de cupons fiscais de pequenos comércios. "
    "Ajuda a localizar dados, conferir totais e indicar divergências para revisão humana."
)
INTERFACE = (
    "A pessoa envia uma foto ou PDF de um cupom e pergunta por texto ou voz, "
    "recebendo os dados encontrados, a origem dos valores e pontos a conferir."
)

RESPOSTAS = {
    1: "b",
    2: "c",
    3: "a",
    4: "a",
    5: "d",
    6: "c",
    7: "b",
    8: "a",
    9: "b",
    10: "c",
    11: "b",
}

# Prática 4: qual estratégia de memória você usaria no seu Trabalho Orientado, e por quê? (custo e o que precisa ser lembrado)
ESTRATEGIA_MEMORIA = (
    "Janela de quatro trocas. As perguntas seguintes costumam usar o emitente, a data, "
    "os itens e o total do mesmo cupom. Manter os turnos recentes e reenviar no máximo "
    "uma imagem anterior limita o crescimento dos tokens e evita a chamada extra do resumo. "
    "Se o cupom sair da janela, a pessoa pode reenviá-lo."
)


if __name__ == "__main__":
    faltando = [q for q, r in RESPOSTAS.items() if str(r).strip().lower() not in ("a", "b", "c", "d")]
    print("Aluno:", ALUNO or "NOME NÃO PREENCHIDO")
    print("Tema do Trabalho Orientado:", TEMA_TRABALHO or "AINDA NÃO DEFINIDO")
    print("Interface imaginada:", INTERFACE or "FALTANDO")
    print("Respostas:", {q: str(r).strip().lower() for q, r in RESPOSTAS.items()})
    print("Estratégia de memória:", "preenchida" if ESTRATEGIA_MEMORIA.strip() else "FALTANDO")
    if faltando:
        print("Atenção, perguntas sem resposta válida:", faltando)
    elif all(campo.strip() for campo in (ALUNO, TEMA_TRABALHO, INTERFACE, ESTRATEGIA_MEMORIA)):
        print("Entrega completa. Envie o link do seu repositório (ou o .zip, sem .env e sem .venv) pelo portal.")
