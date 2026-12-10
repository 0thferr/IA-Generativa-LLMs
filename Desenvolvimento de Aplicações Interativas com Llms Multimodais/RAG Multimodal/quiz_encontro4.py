"""Entrega do Encontro 4: identificação, Trabalho Orientado, quiz e as decisões do seu RAG.

Preencha os campos abaixo e rode:
    python praticas/quiz_encontro4.py
As perguntas estão em praticas/QUIZ4.md.
"""

ALUNO = "Thaís da Silva Ferreira"
MATRICULA = ""        # opcional

# Trabalho Orientado: que documentos e imagens do seu domínio você pretende usar? (não precisa tê-los indexado)
DOCUMENTOS = (
    "Pretendo usar fotos e PDFs de cupons fiscais fictícios ou públicos, sem dados pessoais, "
    "e guias públicos de leitura de cupons para apoiar a conferência de itens, totais e divergências."
)

RESPOSTAS = {
    1: "b",
    2: "c",
    3: "a",
    4: "c",
    5: "b",
    6: "d",
    7: "a",
    8: "b",
    9: "b",
    10: "c",
}

# As decisões do seu RAG, em uma ou duas frases cada (vão para o relatório final):
CHUNK = (
    "Escolho chunks de 800 caracteres com sobreposição de 150 para preservar instruções próximas "
    "aos cortes. Com BM25, essa configuração subiu de 19 para 21 acertos em primeiro lugar em "
    "24 perguntas, em comparação com 300 caracteres e sobreposição de 60."
)
BUSCA = (
    "Escolho BM25, que obteve Acerto@1 de 0,88, Acerto@5 de 1,00 e MRR de 0,93 com chunks de "
    "800 caracteres. Encontrou a página certa em primeiro nas oito perguntas literais e entre "
    "os cinco primeiros resultados nas sete paráfrases."
)
FIGURAS = (
    "Escolho descrições textuais de um modelo de visão, guardadas em cache após uma chamada por "
    "imagem nova, para indexar rótulos e valores visíveis nos cupons. Na Prática 8, a descrição "
    "trouxe o painel da cafeteira em primeiro e sustentou a citação sobre a descalcificação, "
    "enquanto o índice sem descrições levou o modelo a dizer que não encontrou a informação."
)


if __name__ == "__main__":
    faltando = [q for q, r in RESPOSTAS.items() if str(r).strip().lower() not in ("a", "b", "c", "d")]
    decisoes = {"chunk": CHUNK, "busca": BUSCA, "figuras": FIGURAS}
    print("Aluno:", ALUNO or "NOME NÃO PREENCHIDO")
    print("Documentos do Trabalho Orientado:", DOCUMENTOS or "FALTANDO")
    print("Respostas:", {q: str(r).strip().lower() for q, r in RESPOSTAS.items()})
    for nome, valor in decisoes.items():
        print(f"Decisão sobre {nome}:", "preenchida" if valor.strip() else "FALTANDO")
    if faltando:
        print("Atenção, perguntas sem resposta válida:", faltando)
    elif ALUNO and DOCUMENTOS.strip() and all(v.strip() for v in decisoes.values()):
        print("Entrega completa. Envie só este arquivo, praticas/quiz_encontro4.py, pelo portal.")
