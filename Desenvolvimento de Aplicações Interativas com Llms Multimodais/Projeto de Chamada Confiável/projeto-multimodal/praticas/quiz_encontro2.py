"""Entrega do Encontro 2: identificação, tema do Trabalho Orientado, quiz e justificativa da Prática 3.

Preencha os campos abaixo e rode:
    python praticas/quiz_encontro2.py
As perguntas estão em praticas/QUIZ.md.
"""

ALUNO = "Thais da Silva Ferreira"            # seu nome completo
MATRICULA = ""        # opcional

# Trabalho Orientado: comece a pensar no tema. Uma ou duas frases bastam por enquanto.
TEMA_TRABALHO = "Aplicação multimodal para leitura de notas fiscais e recibos por imagem, com extração de emitente, data, total e itens em JSON, validação dos valores e encaminhamento de casos duvidosos para revisão humana."

RESPOSTAS = {
    1: "b",   # API: contrato de comunicação entre programas
    2: "c",   # proteger a chave fora do GitHub
    3: "a",   # instruções do agente de código
    4: "b",   # esquema garante formato, não veracidade
    5: "d",   # 401: não repetir; corrigir credencial/permissão
    6: "a",   # jitter distribui retentativas
    7: "c",   # redução de blocos/tokens conforme enunciado
    8: "b",   # caixas numeradas indicam regiões de interesse
}

# Prática 3: qual variante você escolheria para produção, e por quê? (acurácia e tokens)
JUSTIFICATIVA_P3 = "A escolha final deve ser confirmada pelos resultados medidos nas três variantes. Como critério de produção, escolheria a variante que apresentar maior acurácia por campo sem aumento desnecessário de tokens. Se a variante few-shot (B) mantiver a acurácia próxima da melhor e consumir menos tokens que o prompt visual (C), ela será a opção mais equilibrada. Não registrei uma vencedora experimental antes de executar praticas/p3_prompts.py; a justificativa deve ser ajustada aos números obtidos no arquivo de resultados."


if __name__ == "__main__":
    faltando = [q for q, r in RESPOSTAS.items() if str(r).strip().lower() not in ("a", "b", "c", "d")]
    print("Aluno:", ALUNO or "NOME NÃO PREENCHIDO")
    print("Tema do Trabalho Orientado:", TEMA_TRABALHO or "AINDA NÃO DEFINIDO: comece a pensar nele")
    print("Respostas:", {q: str(r).strip().lower() for q, r in RESPOSTAS.items()})
    print("Justificativa da Prática 3:", "preenchida" if JUSTIFICATIVA_P3.strip() else "FALTANDO")
    if faltando:
        print("Atenção, perguntas sem resposta válida:", faltando)
    elif ALUNO and JUSTIFICATIVA_P3.strip():
        print("Entrega completa. Envie o link do seu repositório (ou o .zip, sem o arquivo .env) pelo portal.")
