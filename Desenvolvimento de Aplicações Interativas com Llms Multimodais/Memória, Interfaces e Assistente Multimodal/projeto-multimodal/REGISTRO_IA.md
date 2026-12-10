# Registro do uso de assistentes de IA

O Trabalho Orientado pede o registro transparente e crítico do uso de assistentes de IA. Acrescente uma linha a cada uso relevante.

| Data | Ferramenta e modo | O que pedi | O que o assistente fez bem | O que eu corrigi ou recusei |
| --- | --- | --- | --- | --- |
| 30/11/2026 | OpenAI Codex | Completar a Tarefa 3. Na Prática 5A, implementar o botão **Limpar** no passo Blocks. | Ligou o botão à imagem, à pergunta, à resposta e ao consumo. Conferiu a limpeza dos quatro componentes no navegador. | Na revisão técnica, a pergunta de exemplo passou de valor inicial a texto de orientação, para que o campo possa ficar vazio. |
| 30/11/2026 | OpenAI Codex | Completar o quiz, personalizar o assistente, validar as práticas e empacotar o projeto. | Implementou os ajustes abaixo e conferiu as interfaces, o tratamento de PDF, a memória e a API local. | A validação distinguiu chamadas locais, respostas controladas e a síntese de voz real. Nome e tema foram confirmados por Thaís da Silva Ferreira. |
| 30/11/2026 | OpenAI Codex | Retomar a validação após a configuração da chave do Groq. | Executou as práticas com o provedor, registrou as medições e testou o assistente com PDF, voz e recortes de três comprovantes públicos. | Registrou a data ausente nos cupons de exemplo, a leitura inconclusiva em um comprovante e um detalhe sem apoio no recorte em outro. O ZIP contém apenas o código, a documentação e exemplos fictícios. |
| 30/11/2026 | GitHub Copilot (Agent, VS Code) | Implementar o botão **Limpar** no passo 3 da Prática 5A. | Adicionou o botão aos controles de entrada e ligou seu clique à limpeza de imagem, pergunta, resposta e consumo. | A autora informou que concluiu a etapa no VS Code. Na integração, o Codex preservou o texto de orientação no campo da pergunta e o tratamento de falhas do provedor. |

## Arquivos alterados

| Arquivo | Motivo |
| --- | --- |
| `praticas/quiz_encontro3.py` | Identificação, tema, interface, estratégia de memória e 11 respostas. |
| `praticas/p4_conversa.py` | Medição das perguntas sem cache local e indicação das chamadas extras do resumo. |
| `praticas/p5a_gradio_do_zero.py` | Botão Limpar proposto pelo Copilot e mensagens de erro nos demos com modelo. |
| `praticas/demo_app_como_api.py` | Mensagem direta quando a extração falha no servidor. |
| `app/extrator.py` e `app/extrator_streamlit.py` | Orientação sobre resolução e tratamento de arquivos. No Streamlit, o diretório temporário é removido após a extração. |
| `app/assistente.py` | PDF digital sem pergunta, prévia de transcrição, limite de imagens e indicação de tokens estimados. |
| `src/contexto.py` | Preservação do histórico quando o resumo falha. |
| `src/documentos.py` | Fechamento do PDF e criação de pasta de imagens somente quando há página para renderizar. |
| `src/audio.py` | Arquivo de voz distinto para cada resposta. |
| `src/cliente.py` | Indicação de quando o streaming precisou estimar a contagem de tokens. |
| `prompts/assistente_v1.md` | Instruções para conferência de cupons, cálculos e revisão de divergências. |
| `dados/exemplos/cupom_*.png` | Cupons fictícios gerados pelos scripts para exercitar as práticas. |
| `README.md` e `REGISTRO_IA.md` | Comandos, resultados da validação e registro do uso efetivo de IA. |
