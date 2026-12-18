# ✦ Matinta

**Agente inteligente de busca, análise e gestão de candidaturas.**

A Matinta é um projeto open source que busca tornar a procura por oportunidades profissionais mais estratégica, organizada e acessível por meio de inteligência artificial e automação.

A proposta é encontrar vagas, analisar a compatibilidade com o perfil profissional, personalizar currículos e auxiliar no preenchimento de candidaturas, mantendo o candidato no controle das decisões.

Como a figura do folclore que age em silêncio e sinaliza o que importa, a Matinta pretende reduzir o trabalho repetitivo da busca por emprego sem abrir mão da precisão das informações e da autonomia de quem está se candidatando.

## ✦ Objetivos

- Encontrar oportunidades alinhadas ao perfil e aos objetivos profissionais.
- Analisar requisitos técnicos e critérios de elegibilidade.
- Avaliar a compatibilidade entre candidatos e vagas.
- Preparar currículos personalizados sem inventar informações.
- Auxiliar no preenchimento de formulários de candidatura.
- Registrar e acompanhar processos seletivos.
- Manter o candidato no controle de informações e decisões sensíveis.

## ✦ Como funciona

A arquitetura planejada contempla as seguintes etapas:

1. **Busca:** identificação de oportunidades em plataformas de recrutamento e páginas de carreiras.
2. **Análise:** comparação dos requisitos das vagas com o perfil profissional.
3. **Personalização:** preparação de currículos e informações relevantes para cada oportunidade.
4. **Automação:** navegação e preenchimento de formulários por meio do navegador.
5. **Aprovação:** solicitação de intervenção humana em etapas sensíveis e antes do envio de candidaturas.
6. **Acompanhamento:** registro do histórico e dos resultados dos processos seletivos.

## ✦ Tecnologias

| Tecnologia | Responsabilidade |
|---|---|
| Python 3.12+ | Linguagem principal |
| LangGraph | Orquestração dos fluxos do agente |
| Google Gemini API | Interpretação e geração de conteúdo com IA |
| Playwright | Automação de navegador |
| Pydantic | Validação e estruturação de dados |
| SQLite | Persistência de dados |
| aiosqlite | Acesso assíncrono ao banco de dados |
| pytest | Testes automatizados |
| Ruff | Análise e padronização do código |

As tecnologias estão sendo incorporadas gradualmente durante o desenvolvimento.

## ✦ Arquitetura do projeto

A aplicação utiliza uma organização modular para separar responsabilidades e facilitar manutenção, testes e evolução.

```text
Matinta/
├── src/
│   └── matinta/
│       ├── core/
│       ├── profile/
│       ├── database/
│       ├── integrations/
│       └── main.py
├── skills/
├── tests/
├── data/
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

- `core/`: lógica central e orquestração dos fluxos.
- `profile/`: modelos e gerenciamento de perfis profissionais.
- `database/`: persistência e acesso aos dados.
- `integrations/`: comunicação com serviços externos.
- `skills/`: instruções e capacidades especializadas do agente.
- `tests/`: testes automatizados.
- `data/`: armazenamento local, não versionado pelo Git.

A estrutura poderá evoluir conforme novas funcionalidades forem implementadas.

## ✦ Instalação e configuração

### Pré-requisitos

- Python 3.12 ou superior.
- Git.
- Acesso ao terminal.
- Chave de API do Google Gemini para utilizar os recursos de inteligência artificial, quando integrados.

### 1. Clone o repositório

```bash
git clone https://github.com/rayanepontes/Matinta.git
cd Matinta
```

### 2. Crie um ambiente virtual

O ambiente virtual isola as dependências da Matinta das bibliotecas instaladas globalmente no computador.

**macOS / Linux:**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

**Windows:**

```bash
py -3.12 -m venv .venv
.venv\Scripts\activate
```

### 3. Instale as dependências

Atualize o instalador de pacotes:

```bash
python -m pip install --upgrade pip
```

Instale o projeto e suas dependências:

```bash
python -m pip install -e ".[dev]"
```

O comando instala a Matinta em modo editável (`-e`), permitindo modificar o código-fonte sem precisar reinstalar o pacote a cada alteração.

O grupo `[dev]` adiciona ferramentas utilizadas durante o desenvolvimento, como pytest e Ruff.

As dependências e configurações do projeto estão centralizadas no arquivo `pyproject.toml`.

### 4. Configure as variáveis de ambiente

Quando as integrações estiverem disponíveis, copie o arquivo de exemplo:

```bash
cp .env.example .env
```

Configure as variáveis necessárias no arquivo `.env`, incluindo as credenciais exigidas pelas integrações.

**Nunca compartilhe seu arquivo `.env` ou envie credenciais para o GitHub.**

### 5. Verifique a instalação

Confira se as dependências estão consistentes:

```bash
python -m pip check
```

Execute os testes:

```bash
python -m pytest
```

> A aplicação ainda está em desenvolvimento. A instalação das dependências configura o ambiente, mas não significa que todas as funcionalidades estejam implementadas ou disponíveis.

## ✦ Privacidade e segurança

A Matinta tem como princípio separar o código-fonte dos dados pessoais de cada usuário.

A proposta é adotar uma abordagem local-first, mantendo perfis profissionais, currículos, históricos e sessões de navegador no ambiente local de cada instalação.

Diretrizes:

- Não versionar dados pessoais ou currículos.
- Não armazenar credenciais diretamente no código.
- Não compartilhar chaves de API.
- Minimizar os dados enviados a serviços externos.
- Utilizar dados fictícios em exemplos e testes públicos.
- Não inventar experiências, qualificações ou informações profissionais.
- Exigir aprovação humana antes do envio de candidaturas.
- Respeitar as regras e limitações das plataformas utilizadas.

O armazenamento local não elimina a necessidade de proteger os dados nem significa que nenhuma informação será transmitida a serviços externos. As integrações com IA deverão considerar transparência e minimização de dados.

## ✦ Desenvolvimento

O desenvolvimento da Matinta é incremental, com foco em modularidade, validação de dados, testes e separação de responsabilidades.

A estratégia contempla:

- Implementação da orquestração com LangGraph.
- Desenvolvimento das Skills especializadas.
- Integração com o Gemini.
- Modelagem do perfil profissional.
- Persistência com SQLite.
- Automação de navegador com Playwright.
- Geração de currículos personalizados.
- Aprovação humana e acompanhamento de candidaturas.

Contribuições e sugestões são bem-vindas. Antes de incorporar componentes de outros projetos open source, suas licenças, segurança e manutenção devem ser avaliadas.

## ✦ Status do projeto

**Em desenvolvimento — estruturação inicial.**

A estrutura do projeto, o ambiente Python e as dependências estão sendo configurados. As funcionalidades do agente serão implementadas e testadas gradualmente.

---

**Matinta — Automação silenciosa. Candidaturas precisas.**
- [ ] Testes de segurança e validação dos fluxos.

---

*Matinta — Automação silenciosa. Candidaturas precisas.*
