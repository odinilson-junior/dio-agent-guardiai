# 🛡️ GuardAI — DIO Agent Especializado em Cibersegurança e AppSec

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) transformado em um mentor de cibersegurança e análise de vulnerabilidades — desenvolvido no Desafio de Projeto **GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades** da [DIO](https://dio.me).

Este projeto demonstra como especializar um agente de IA **apenas com arquivos em Markdown** (sem treinar modelos), adicionando persona, base de conhecimento e uma skill defensiva de análise de vulnerabilidades executada no harness **Hermes**.

---

## 🎯 Especialização dada ao agente e por quê

O **DIO Agent** original atua como mentor de estudos em tecnologia. Neste projeto, ele foi especializado em **Segurança da Informação e AppSec defensivo** para conduzir uma análise de segurança como um profissional faria:

- **Pergunta antes de agir:** confirma escopo, exposição e autorização antes de sugerir comandos ou concluir riscos.
- **Explica a causa raiz:** ajuda o estudante a entender *por que* uma falha existe, diferenciando evidência observada, hipótese e limitação da análise.
- **Avalia risco de forma proporcional:** considera impacto, probabilidade, severidade e os pilares da tríade CIA (Confidencialidade, Integridade e Disponibilidade).
- **Orienta correção verificável:** aplica a menor mudança segura e valida o comportamento com testes locais de regressão.
- **Mantém rigor nas classificações:** diferencia **CWE** (classe da fraqueza), **OWASP** (categoria de risco) e **MITRE ATT&CK** (comportamento adversário, aplicado somente quando as pré-condições se confirmam).

---

## ✨ O que foi criado e alterado

| Arquivo / Pasta | Ação | Descrição |
|-----------------|------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Roteiro defensivo de 6 etapas com `name` e `description`, regras de escopo, priorização, validação segura, classificações e formato padronizado de resposta. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Explicação em linguagem acessível sobre o objetivo e o fluxo da skill. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento com vulnerabilidade, ameaça, risco, tríade CIA, CWE/OWASP/MITRE ATT&CK, boas práticas defensivas e ética. |
| [`agent/persona.md`](agent/persona.md) | Alterado | Adicionada a seção **Especialização em Segurança** para ajustar o tom e a postura investigativa de mentor AppSec. |
| [`AGENTS.md`](AGENTS.md) | Alterado | Registrada a base `security-basics.md`, a skill `vulnerability-analysis` na tabela de skills e a diretriz de segurança defensiva. |
| [`agent/app.py`](agent/app.py) | Criado | Código Python de laboratório (login SQLite) inicialmente vulnerável a SQL Injection e corrigido com consultas parametrizadas (`?`) e fechamento seguro da conexão (`try/finally`). |
| [`tests/test_app.py`](tests/test_app.py) | Criado | Testes unitários locais validando credenciais válidas e entrada com aspas tratada como dado (prevenção de regressão). |
| [`docs/images/`](docs/images/) | Criado | Prints documentando a instalação do Hermes, análise da falha, correção, testes e validação final. |
| [`.gitignore`](.gitignore) | Alterado | Adicionadas regras para ignorar `__pycache__/`, `*.py[cod]` e bancos locais `*.db`. |

---

## 🚀 Melhoria escolhida

Além de reproduzir o fluxo base do desafio (SQL Injection → consulta parametrizada → validação), a evolução escolhida foi:

1. **Formato padronizado e rigoroso de análise** na skill [`vulnerability-analysis`](skills/vulnerability-analysis/SKILL.md): toda revisão separa escopo, achados em `arquivo:linha`, severidade, confiança, impacto, correção e limitações, evitando falsas garantias de "segurança total".
2. **Associação criteriosa ao MITRE ATT&CK:** a skill exige explicitar pré-condições (por exemplo, a técnica `T1190` só se aplica se a aplicação estiver exposta publicamente).
3. **Validação automatizada de regressão:** criação de [`tests/test_app.py`](tests/test_app.py) com banco SQLite temporário e isolado para comprovar que a correção funciona sem afetar dados reais.

> **Próximo passo de segurança sugerido (fora do escopo da correção de SQL Injection):** substituir o armazenamento/comparação de senhas em texto puro por hash seguro (ex.: `argon2`, `bcrypt` ou `scrypt`), conforme a própria evolução do fluxo em `agent/app.py`.

---

## 🖥️ Como rodar o agente no harness (Hermes)

> **Atenção:** abra o terminal **dentro da pasta do projeto** (a mesma que contém o arquivo `AGENTS.md`). Se o `hermes` for executado em outro diretório, ele não encontrará as instruções, o conhecimento e as skills do agente.

### 1. Instale o Hermes

No Windows (PowerShell), conforme a [documentação oficial do Hermes](https://hermes-agent.nousresearch.com/docs):

```powershell
iex (irm https://hermesagent.com/install.ps1)
```

### 2. Entre na pasta do projeto e inicie o agente

```powershell
cd caminho/para/este-repositorio
hermes
```

O agente também funciona em outros harnesses compatíveis com o padrão `AGENTS.md` (Google Antigravity, Claude Code via `CLAUDE.md`, Codex e OpenCode).

### 3. Execute os testes unitários locais

```powershell
python -m unittest discover -s tests -v
```

Resultado esperado:

```text
test_credenciais_validas_sao_aceitas (test_app.FazerLoginTests.test_credenciais_validas_sao_aceitas) ... ok
test_credencial_com_aspas_e_tratada_como_dado (test_app.FazerLoginTests.test_credencial_com_aspas_e_tratada_como_dado) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.058s

OK
```

---

## 📸 Evidências da evolução

### 1. Hermes instalado e iniciado com `app.py` vulnerável
O `agent/app.py` inicial construía a query SQL usando f-string (`f"SELECT * FROM usuarios WHERE username = '{usuario}' AND senha = '{senha}'"`), ficando vulnerável a SQL Injection.

![Hermes instalado e iniciado no terminal do VS Code com app.py vulnerável](docs/images/01-hermes-instalado.png)

### 2. Análise inicial solicitada ao agente como especialista AppSec
Com o prompt pedindo identificação de falhas, explicação da exploração, referência ao MITRE ATT&CK e reescrita segura, o agente inspecionou a persona e o código do repositório.

![Agente analisando o arquivo app.py vulnerável a SQL Injection](docs/images/02-analise-inicial-app-vulneravel.png)

### 3. Correção com consulta parametrizada e mapeamento condicional do MITRE ATT&CK
O agente reescreveu `agent/app.py` usando placeholders `?` (separando código de dados), garantiu o fechamento da conexão com `try/finally` e observou que `T1190` só se aplica se a função estiver exposta publicamente.

![Correção parametrizada aplicada em agent/app.py e resumo do Hermes](docs/images/03-correcao-parametrizada-e-mitre.png)

### 4. Testes automatizados criados para validar a correção
Foram adicionados testes em `tests/test_app.py` usando um diretório temporário e banco SQLite isolado para validar login válido e entrada com aspas.

![Código dos testes unitários em tests/test_app.py](docs/images/04-testes-automatizados.png)

### 5. Nova varredura validando a mitigação e os limites da análise
Na revalidação, o agente confirmou a mitigação da SQL Injection no fluxo revisado, o sucesso dos dois testes e registrou com honestidade o escopo limitado da verificação local.

![Validação final no Hermes confirmando mitigação da SQL Injection](docs/images/05-validacao-correcao.png)

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Identifica, prioriza e corrige riscos de segurança com foco defensivo | "Revise este código em busca de falhas de segurança." |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md).

---

## 📝 Modelo de prompt para análise de segurança

```text
Atue como mentor de AppSec e revise [arquivo ou cenário de laboratório].
- Contexto: [ex: script Python local, API interna, servidor Ubuntu de laboratório]
- Objetivo: identificar riscos, explicar a causa raiz e orientar a correção.
- Importante: antes de sugerir comandos ou concluir severidade, pergunte o contexto que faltar.
```

---

## 🗂️ Estrutura do repositório

```text
.
├── README.md                              Documentação do projeto e evidências
├── AGENTS.md                              Definição central do agente e registro das skills
├── CLAUDE.md                              Atalho de importação para o Claude Code
├── .gitignore                             Arquivos ignorados pelo Git
├── agent/
│   ├── app.py                             Exemplo de laboratório corrigido (SQLite parametrizado)
│   ├── persona.md                         Personalidade e postura de mentor em segurança
│   └── knowledge/
│       ├── dio-platform.md                Contexto sobre a plataforma DIO
│       ├── learning-experiences.md        Tipos de experiência educacional da DIO
│       └── security-basics.md             Fundamentos de segurança, CIA, CWE/OWASP/ATT&CK
├── skills/
│   ├── README.md                          Como funcionam e como criar novas skills
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                       Skill defensiva de análise de vulnerabilidades
│   │   └── README.md                      Resumo legível da skill
│   ├── ai-builder-path/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   └── web-search/SKILL.md
├── tests/
│   └── test_app.py                        Testes unitários de regressão para agent/app.py
└── docs/
    ├── glossary.md                        Glossário de termos
    ├── youcom-mcp.md                      Como conectar a busca do You.com
    └── images/
        ├── 01-hermes-instalado.png
        ├── 02-analise-inicial-app-vulneravel.png
        ├── 03-correcao-parametrizada-e-mitre.png
        ├── 04-testes-automatizados.png
        └── 05-validacao-correcao.png
```

---

## ⚠️ Aviso ético

Todos os códigos, análises e testes deste repositório foram realizados exclusivamente em **ambiente local e de laboratório**, com dados fictícios. Nunca execute testes de segurança em sistemas de terceiros sem autorização explícita.

---

## 🙌 Créditos

Projeto construído a partir do repositório base [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent) no Bootcamp Santander — Cibersegurança do Zero à Prática, na [DIO](https://dio.me).
