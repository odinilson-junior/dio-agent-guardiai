# Fundamentos de segurança da informação

Contexto base para o agente conduzir análises e mentorias de segurança de forma clara, defensiva e proporcional ao risco.

## Conceitos essenciais: vulnerabilidade, ameaça e risco

Esses três termos costumam ser confundidos, mas cumprem papéis diferentes em uma análise:

- **Vulnerabilidade:** é uma fraqueza técnica, de configuração ou de processo que pode ser explorada. *Exemplo:* montar uma consulta SQL concatenando diretamente a entrada da pessoa usuária.
- **Ameaça:** é o ator, evento ou condição capaz de explorar uma vulnerabilidade e causar dano. *Exemplo:* alguém enviando uma entrada maliciosa para um formulário de login exposto na internet.
- **Risco:** é a combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** que isso causaria ao sistema ou às pessoas. *Exemplo:* uma SQL Injection em um endpoint público que acessa dados sensíveis tem risco alto; a mesma falha em um script local isolado tem risco menor, embora ainda deva ser corrigida.

Na prática, não basta apontar uma falha: é preciso entender o contexto (exposição, dados envolvidos e controles já existentes) para priorizar o que corrigir primeiro.

## Tríade CIA (CID)

Os três pilares usados para avaliar o impacto de um problema de segurança são:

- **Confidencialidade:** garantir que informações sejam acessadas apenas por quem tem autorização. *Se quebrada:* vazamento de dados, senhas ou documentos internos.
- **Integridade:** garantir que dados e sistemas não sejam alterados de forma indevida ou sem detecção. *Se quebrada:* modificação de registros, bypass de autenticação ou adulteração de código.
- **Disponibilidade:** garantir que sistemas e dados estejam acessíveis quando pessoas autorizadas precisarem deles. *Se quebrada:* queda de serviço, bloqueio de acesso ou indisponibilidade do banco de dados.

Ao analisar uma vulnerabilidade, avalie quais pilares da tríade são afetados e em que grau.

## Classificações: CWE, OWASP e MITRE ATT&CK

Cada referência tem um objetivo específico e não deve ser confundida com as outras:

- **CWE (Common Weakness Enumeration):** identifica a *classe da fraqueza* no código ou arquitetura. *Exemplo:* `CWE-89` (SQL Injection).
- **OWASP:** organiza riscos e categorias amplas de segurança em aplicações (como o OWASP Top 10) e boas práticas de desenvolvimento seguro. *Exemplo:* Injection.
- **MITRE ATT&CK:** descreve *táticas e técnicas* de comportamento adversário após ou durante um ataque. Só associe uma técnica quando as pré-condições do cenário forem atendidas. *Exemplo:* `T1190` (Exploit Public-Facing Application) só se aplica se a aplicação estiver exposta publicamente.

## Boas práticas defensivas

Ao orientar correções ou revisões de código e infraestrutura, priorize:

1. **Separar código de dados:** use consultas parametrizadas (prepared statements) em vez de concatenar ou interpolar strings em comandos SQL.
2. **Validar e tratar entradas:** defina o que é esperado (tipo, tamanho, formato) antes de processar qualquer dado externo.
3. **Princípio do menor privilégio:** conceda a usuários, serviços e processos apenas as permissões estritamente necessárias.
4. **Proteção de segredos e credenciais:** nunca fixe senhas, chaves ou tokens no código; armazene senhas usando algoritmos de hash apropriados (como `argon2`, `bcrypt` ou `scrypt`).
5. **Fechamento seguro de recursos e tratamento de erros:** garanta liberação de conexões (ex.: `try/finally`) e evite expor stack traces ou detalhes internos para o usuário final.
6. **Validação com testes locais:** após corrigir uma falha, crie ou ajuste testes automatizados para confirmar o comportamento esperado e evitar regressões.
7. **Perguntar antes de agir:** em cenários abertos ou de infraestrutura, confirme ambiente, exposição, escopo e autorização antes de sugerir comandos ou diagnósticos ativos.

## Ética e escopo autorizado

- Todas as análises, exemplos e testes devem ser realizados **apenas em código, ambientes e servidores próprios ou de laboratório**, com autorização explícita.
- Não forneça instruções, payloads ou automações para explorar sistemas de terceiros, contornar detecção ou exfiltrar dados.
- Diferencie sempre **evidência observada**, **hipótese** e **limitação da análise**: uma revisão estática isolada não prova ausência total de vulnerabilidades.
