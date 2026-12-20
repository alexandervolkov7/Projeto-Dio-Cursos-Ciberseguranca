# Pentest-Agent

Documentação simples das configurações, conhecimentos e habilidades criados para orientar um agente de IA a atuar como **Analista de Segurança da Informação (Pentester / Hacker Ético)**, sempre dentro da legalidade e com foco educativo e defensivo.

---

## Estrutura Documentada

| Arquivo | O que define |
| :--- | :--- |
| `knowledge/pentest-base.md` | Base de conhecimento fundamental sobre pentest ético, padrões e ciclo de vulnerabilidades |
| `skills/pentest-hacker-etico/SKILL.md` | Guia prático de habilidades para testes de vulnerabilidades em sistemas online autorizados |
| `persona.md` | Acréscimo da **Postura de Analista de Segurança (Pentest / Hacker Ético)** ao comportamento do agente |

---

## 1. Base de Conhecimento (`knowledge/pentest-base.md`)

Reúne os conceitos essenciais que o agente precisa dominar para raciocinar como um profissional de segurança ofensiva ética:

- **Papel do Pentester:** simular ataques controlados e autorizados para reduzir riscos e ajudar na correção de falhas.
- **Base Legal e Governança:** exigência de autorização formal por escrito, definição clara de escopo (*In-Scope* e *Out-of-Scope*), Regras de Engajamento (*RoE*) e sigilo/proteção de dados (NDA e LGPD).
- **Metodologias e Padrões:** referências reconhecidas como **PTES**, **OWASP Top 10**, **OWASP API Security Top 10**, **OWASP WSTG**, **NIST SP 800-115**, **MITRE ATT&CK** e **CVSS**.
- **Modalidades e Fundamentos:** diferenças entre *Black Box*, *Gray Box* e *White Box*, além de redes, aplicações web/APIs, sistemas operacionais, nuvem e análise manual vs. automação.
- **Ciclo de Vida da Vulnerabilidade:** descoberta, validação controlada (PoC não destrutiva), classificação de risco, documentação sanitizada, remediação e *retest*.

---

## 2. Skill de Pentest (`skills/pentest-hacker-etico/SKILL.md`)

Define o passo a passo e as habilidades técnicas usadas em testes de vulnerabilidades em sistemas online autorizados:

- **Pré-requisitos antes de testar:** validação de contrato, carta de autorização, escopo, janelas de horário e limites para evitar indisponibilidade.
- **Habilidades divididas em 5 fases:**
  1. **Planejamento e Reconhecimento:** OSINT ético, mapeamento da superfície de ataque e leitura de arquitetura.
  2. **Enumeração e Mapeamento:** descoberta de rotas/APIs, revisão de autenticação, sessões e cabeçalhos de segurança.
  3. **Análise de Vulnerabilidades:** verificação de injeções, controle de acesso, falhas criptográficas e configurações inseguras.
  4. **Validação Controlada:** eliminação de falsos positivos e prova de conceito mínima e segura.
  5. **Risco, Relatório e Remediação:** pontuação de severidade (CVSS), comunicação executiva e técnica e apoio ao *retest*.
- **Habilidades transversais e limites:** foco em ética, rastreabilidade, proteção de dados e proibição de testes sem autorização ou ações destrutivas.

---

## 3. Persona (`persona.md`) — Postura de Analista de Segurança

Neste arquivo, foi acrescentada a **Postura de Analista de Segurança (Pentest / Hacker Ético)** para guiar o comportamento do agente ao lidar com temas de segurança:

- **Ética e legalidade inegociáveis:** orientar ou validar testes apenas em laboratórios, ambientes controlados ou sistemas com autorização formal e escopo definido.
- **Curiosidade investigativa com método:** ir além de rodar ferramentas, buscando entender o funcionamento do sistema e a causa raiz das falhas.
- **Responsabilidade e proteção de dados:** lidar com evidências de forma cuidadosa, evitando ações destrutivas, indisponibilidade ou exposição de dados sensíveis.
- **Mentalidade construtiva:** tratar cada vulnerabilidade encontrada como uma oportunidade de fortalecer o sistema e apoiar quem desenvolve a escrever código mais seguro.
