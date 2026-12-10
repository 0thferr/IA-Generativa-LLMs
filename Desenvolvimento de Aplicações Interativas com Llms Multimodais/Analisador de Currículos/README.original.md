# Analisador Automático de Currículos (POC)

Este repositório contém o projeto de uma Prova de Conceito (POC) para a construção de um **Analisador Automático de Currículos** utilizando **LLMs, Pydantic e LangChain**. 

O objetivo do sistema é otimizar o processo de triagem para a vaga de **Engenheiro(a) de IA**, tornando a análise mais ágil, transparente e imparcial, permitindo a transição futura da ferramenta para um produto interno da empresa.

---

## 📌 Objetivos da POC

1. **Leitura de Documentos:** Suportar a ingestão de currículos nos formatos PDF e DOCX.
2. **Extração Estruturada:** Extrair informações dos candidatos utilizando modelos do Pydantic para validação e consistência dos dados.
3. **Interpretação da Vaga:** Analisar automaticamente os requisitos contidos na descrição da vaga.
4. **Pontuação e Comparação:** Rankear e comparar os candidatos com base em critérios objetivos e bem definidos.
5. **Responsabilidade Ética e Legal:** Garantir a transparência dos critérios adotados, a mitigated de vieses algorítmicos e o alinhamento com as diretrizes da LGPD (Lei Geral de Proteção de Dados).

---

## 🛠️ Tecnologias e Bibliotecas Utilizadas

- **Linguagem:** Python 3.x
- **Ambiente de Execução:** Google Colab
- **Gerenciador de Pacotes:** `uv`
- **Orquestração de LLMs:** LangChain
- **Validação de Dados:** Pydantic
- **Leitura de Arquivos:** Bibliotecas para processamento de arquivos `.pdf` e `.docx`

---

## 📁 Fonte de Dados

Os dados de currículos e a descrição da vaga são clonados automaticamente a partir do repositório:
- **Repositório:** [llm_datasets/curriculos](https://github.com/renansantosmendes/llm_datasets/tree/main/curriculos)

### Regras de Manipulação dos Dados:
- **Descrição da Vaga:** O arquivo `00_descricao_vaga_engenheiro_ia.docx` é exclusivo para a extração dos requisitos da vaga e **não deve** ser tratado como currículo.
- **Currículos:** Todos os demais arquivos `.pdf` e `.docx` representam os candidatos a serem analisados.
- **Arquivos do Professor:** Arquivos com o prefixo `gabarito_*` são de uso exclusivo para avaliação e **devem ser ignorados** na solução.

---

## 🔑 Configuração de Segredos (Secrets no Colab)

Para manter a segurança e evitar o vazamento de credenciais do serviço de LLM, **nunca** insira senhas ou chaves diretamente no código.

Configure as credenciais no menu lateral do Google Colab:
1. Abra a aba **Secrets** (ícone de chave 🔑 na barra lateral esquerda).
2. Adicione os seguintes segredos:
   - `PGL_REGISTRATION_NUMBER`
   - `PGL_PASSWORD`
3. Habilite o acesso ao notebook para ambas as chaves.

---

## 📐 Diretrizes Técnicas e Boas Práticas de Código

Para garantir a corretude nos testes automatizados e a qualidade de engenharia do projeto, observe as seguintes regras:

1. **Assinaturas Inalteradas:** Não altere nomes de funções, métodos ou classes pré-definidas (ex.: `read_resume_text`, `build_extraction_chain`, `score_candidate`).
2. **Implementação de Ocorrências:** Substitua todos os blocos `raise NotImplementedError(...)` pelas suas respetivas implementações.
3. **Ordem de Execução:** Execute as células sequencialmente, pois os passos posteriores dependem diretamente das classes e funções anteriores.
4. **Docstrings e Tipagem:**
   - **Docstrings em Inglês:** Completas, descrevendo parâmetros, retorno e exemplos de uso para funções complexas.
   - **Type Hints:** Obrigatórios em parâmetros e retornos de funções/métodos (evitar tipagem em atribuições simples).
5. **Estilo e Limpeza:**
   - **Sem Comentários inline/bloco:** Utilize apenas *docstrings* para documentação.
   - **Sem Emojis/Emoticons:** Mantenha o notebook estritamente técnico e limpo.
   - **Nomes Claros:** Variáveis, funções e classes com nomes descritivos em inglês.
   - **Explicação Textual:** Toda célula de código deve ser imediatamente precedida por uma célula de texto explicando seu propósito.

---

## 🚀 Como Executar o Projeto

1. Abra o arquivo do notebook no **Google Colab**.
2. Garanta que as variáveis de ambiente em **Secrets** foram configuradas corretamente.
3. Execute a primeira célula para realizar o setup inicial e a instalação das dependências via `uv`.
4. Execute as células sequencialmente da primeira à última etapa.
5. Verifique se todas as respostas textuais de análise e ética foram devidamente preenchidas nas células de texto destinadas.