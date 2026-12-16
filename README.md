# ✦ Career Hunter

**Agente inteligente de busca, análise e candidatura a vagas.**

O Career Hunter é um projeto de automação de candidaturas que utiliza inteligência artificial para encontrar oportunidades profissionais, avaliar compatibilidade com o perfil do candidato, personalizar currículos e auxiliar na realização de processos seletivos.

A proposta é transformar a busca por emprego em um processo mais estratégico, organizado e automatizado, sem abrir mão da precisão das informações e do controle do candidato sobre suas candidaturas.

---

## ✦ Objetivos

- Encontrar vagas alinhadas ao perfil profissional e aos objetivos de carreira.
- Analisar requisitos técnicos, experiências e critérios de elegibilidade.
- Calcular a compatibilidade entre o candidato e cada oportunidade.
- Gerar currículos personalizados para cada vaga.
- Automatizar o preenchimento de formulários em plataformas de recrutamento.
- Acompanhar candidaturas e evitar inscrições duplicadas.
- Manter o candidato no controle de decisões e informações sensíveis.

## ✦ Como funciona

O Career Hunter será organizado em etapas:

1. **Busca de oportunidades:** identificação de vagas em plataformas de recrutamento e páginas de carreiras de empresas.
2. **Análise de compatibilidade:** comparação entre os requisitos da vaga e o perfil profissional.
3. **Personalização:** adaptação do currículo e preparação das informações necessárias para a candidatura.
4. **Automação:** navegação nos portais, preenchimento de formulários e anexação de documentos.
5. **Aprovação:** solicitação de intervenção humana em declarações, testes, informações sensíveis e etapas que exigem confirmação.
6. **Acompanhamento:** registro do status, histórico e resultados das candidaturas.

## ✦ Tecnologias

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Google Gemini API | Inteligência artificial e tomada de decisão |
| Playwright | Automação e controle do navegador |
| LangGraph | Orquestração dos fluxos do agente (em avaliação) |
| SQLite | Armazenamento de vagas e candidaturas |
| LaTeX | Estruturação dos currículos |
| Pydantic | Validação e estruturação de dados |

As tecnologias e integrações poderão ser ajustadas durante o desenvolvimento, conforme a auditoria dos projetos utilizados como referência.

## ✦ Estratégia de desenvolvimento

Em vez de desenvolver toda a infraestrutura do zero, o projeto seguirá uma abordagem de reaproveitamento e adaptação de soluções open source.

A trilha inicial contempla:

- Análise de agentes existentes de candidatura automatizada.
- Avaliação de arquiteturas com Gemini, Python e Playwright.
- Investigação de integrações com plataformas como Gupy, LinkedIn e Indeed.
- Seleção de componentes reutilizáveis.
- Desenvolvimento de uma arquitetura própria, adaptada às necessidades do Career Hunter.

Os projetos externos utilizados como referência serão avaliados quanto à licença, manutenção, segurança e funcionamento real antes de qualquer incorporação.

## ✦ Diretrizes e segurança

O Career Hunter deve operar com transparência e responsabilidade.

- Nunca inventar experiências, habilidades, qualificações ou informações profissionais.
- Não realizar autodeclarações ou preencher informações sensíveis sem autorização.
- Não responder avaliações técnicas ou testes em nome do candidato.
- Evitar candidaturas duplicadas.
- Respeitar as regras e limitações das plataformas de recrutamento.
- Proteger credenciais, sessões autenticadas e dados pessoais.
- Registrar somente candidaturas efetivamente confirmadas pelos portais.

**A automação deve facilitar o processo de candidatura, não substituir a autonomia do candidato.**

## ✦ Estrutura planejada

```text
career-hunter/
│
├── app/
│   ├── main.py
│   ├── agent.py
│   ├── browser.py
│   ├── job_search.py
│   ├── job_analyzer.py
│   ├── cv_generator.py
│   ├── application.py
│   ├── approval.py
│   └── tracker.py
│
├── data/
│   ├── profile/
│   ├── jobs/
│   ├── applications/
│   └── database/
│
├── templates/
│   └── cv/
│
├── logs/
│
├── requirements.txt
├── .env.example
└── README.md
```

*Estrutura prevista, sujeita a alterações durante a implementação.*

## ✦ Status do projeto

**Em planejamento e estruturação.**

Etapas previstas:

- [ ] Auditoria de repositórios open source.
- [ ] Definição da arquitetura e das tecnologias.
- [ ] Configuração do ambiente de desenvolvimento.
- [ ] Integração com a Gemini API.
- [ ] Implementação da automação com Playwright.
- [ ] Integração do perfil profissional.
- [ ] Desenvolvimento do gerador de currículos.
- [ ] Implementação do sistema de candidaturas.
- [ ] Registro e acompanhamento dos processos.
- [ ] Testes de segurança e validação dos fluxos.

---

*Career Hunter — menos trabalho repetitivo, mais estratégia na busca por oportunidades.*
