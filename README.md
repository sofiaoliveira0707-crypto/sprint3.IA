# sprint3.IA
Caio Moda Barbieri 
Rm: 566747

Laura Stephanie Vasquez Oliveira 
RM: 567277

Sofia Fernandes de Lima Oliveira
RM: 567824

 Luís Roberto Lanzoni Kihara Júnior
RM: 567406

 Mark Lima Leal
RM: 56676

# BluaDiagnostics Chatbot

## Instalação

1. Instale o Ollama:
https://ollama.com

2. Baixe o modelo:
ollama pull qwen2.5:7b

3. Instale as dependências:
pip install -r requirements.txt

4. Execute:
py main.py

## Persona Escolhida

A persona escolhida foi um assistente clínico virtual voltado para triagem inicial de pacientes em um ambiente HealthTech.

O chatbot foi projetado para:
orientar usuários
coletar sintomas
auxiliar na classificação inicial de risco
oferecer respostas humanizadas
manter foco em segurança clínica
Stack Utilizada
Python
Ollama
Qwen 2.5
SQLite
JSON
VS Code
GitHub
Principais Riscos Clínicos Considerados

O sistema foi desenvolvido considerando possíveis situações de risco clínico, como:

dor no peito
febre alta
falta de ar
sintomas respiratórios
agravamento súbito do quadro clínico

Além disso, o chatbot possui regras de segurança para evitar:

diagnósticos definitivos
recomendações perigosas
respostas inadequadas
substituição de orientação médica profissional
BluaDiagnostics Chatbot
Sobre o Projeto

O BluaDiagnostics Chatbot é um assistente clínico virtual desenvolvido em Python utilizando modelos locais com Ollama.

O sistema foi criado com foco em:

triagem inicial de pacientes
coleta de sintomas
classificação básica de risco
histórico de conversa
segurança de respostas
arquitetura modular
simulação de ambiente HealthTech

O projeto utiliza conceitos de:

Inteligência Artificial
LLMs locais
RAG (Retrieval-Augmented Generation)
memória conversacional
validação de segurança
auditoria de logs
Tecnologias Utilizadas
Python 3.14
Ollama
Modelo Qwen 2.5
SQLite
JSON
Estrutura do Projeto
BluaDiagnostics_Chatbot/
│
├── main.py
├── requirements.txt
│
├── prompts/
│   └── system_prompt.py
│
├── tools/
│   ├── risk_tools.py
│   ├── history_tools.py
│   └── drug_tools.py
│
├── memory/
│   └── memory_manager.py
│
├── rag/
│   └── rag_engine.py
│
├── security/
│   ├── safety_guardrails.py
│   └── audit_logger.py
│
├── schemas/
│   └── tool_schema.py
│
├── database/
│   └── patients.db
│
└── logs/
    └── audit.log
Funcionalidades
Triagem Inteligente

O chatbot realiza perguntas ao paciente para identificar possíveis níveis de risco.

Exemplos:

febre
dor no peito
falta de ar
sintomas respiratórios
Classificação de Risco

O sistema classifica o risco em:

baixo
médio
alto
Memória Conversacional

O chatbot mantém contexto da conversa utilizando gerenciamento de memória.

Sistema de Segurança

Inclui:

validação de respostas
bloqueio de conteúdo inadequado
auditoria de logs
RAG (Retrieval-Augmented Generation)

O sistema possui uma estrutura inicial para integração com documentos médicos e protocolos clínicos.

## Temperatura do Modelo

O projeto permite ajustar a criatividade das respostas utilizando o parâmetro temperature.

Temperatura 0.5
respostas mais objetivas
menor criatividade
maior estabilidade
##

Resposta esperada:
Dor no peito associada à febre pode indicar um quadro respiratório ou cardiovascular.
Recomenda-se procurar atendimento médico imediato.

Características observadas:

resposta mais direta
menor criatividade
foco técnico
menor variação entre execuções

##
Temperatura = 1.0

Resposta esperada:
Entendo. Dor no peito acompanhada de febre pode estar relacionada a diferentes condições, algumas potencialmente graves.
É importante buscar avaliação médica o quanto antes para investigar a causa corretamente.

Características observadas:
linguagem mais natural
maior criatividade
respostas mais variadas

##
Temperatura = 0.1
-> implementado no modelo, faz com que hajam respostas extremamente objetivas
baixa criatividade, mas muito mais diretas e precisas 
pouca variação entre execuções
maior consistência clínica
menor risco de alucinação
