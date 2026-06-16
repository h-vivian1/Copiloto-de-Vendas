<div align="center">
  <br/>
  <h1>🚀 Copiloto de Vendas com IA</h1>
  <p><strong>Atendimento ao Cliente • Priorização de Leads • Quebra de Objeções • Simulação Comercial</strong></p>

  <!-- Badges -->
  <p>
    <img src="https://img.shields.io/badge/Python-3.11%2B-blue?style=flat&logo=python" alt="Python 3.11+"/>
    <img src="https://img.shields.io/badge/Streamlit-1.32%2B-FF4B4B?style=flat&logo=streamlit" alt="Streamlit"/>
    <img src="https://img.shields.io/badge/Groq-llama--3.3--70b-FF6600?style=flat&logo=llama" alt="Groq Llama 3.3"/>
    <img src="https://img.shields.io/badge/License-MIT-green?style=flat" alt="MIT License"/>
    <img src="https://img.shields.io/badge/status-pronto%20para%20produ%C3%A7%C3%A3o-brightgreen?style=flat" alt="Status"/>
  </p>

  <p><em>Um copiloto inteligente que ajuda vendedores a entender melhor o cliente, organizar informações, sugerir respostas e apoiar todo o processo de venda — sem substituir o ser humano.</em></p>

  <br/>
</div>

---

## 📋 Índice

- [Tema Escolhido](#-tema-escolhido)
- [Usuário Principal](#-usuário-principal)
- [Problema Resolvido](#-problema-resolvido)
- [Abordagem](#-abordagem)
- [Funcionalidades](#-funcionalidades)
- [Base de Conhecimento](#-base-de-conhecimento)
- [Exemplo de Uso](#-exemplo-de-uso)
- [Como Executar](#-como-executar)
- [Deploy](#-deploy)
- [Personalização](#-personalização)
- [Tecnologias](#-tecnologias)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Melhorias Futuras](#-melhorias-futuras)
- [Licença](#-licença)

---

## 🎯 Tema Escolhido

**FYS — Marca de refrigerantes do grupo HEINEKEN.** Utilizei a FYS como case real de mercado porque ela representa um desafio autêntico de vendas: uma *Challenger Brand* (marca desafiante) tentando conquistar espaço num mercado dominado por gigantes.

O contexto foi extraído de uma live real com a equipe de marketing da HEINEKEN, que revelou um problema concreto:

> *"A FYS tem menos de 1% de market share em padarias — um canal com 72.000 pontos de venda no Brasil. A força de vendas é focada em cerveja, então as padarias ficam desassistidas. Como usar IA para identificar, priorizar e ativar esses pontos de venda sem depender exclusivamente da força de vendas tradicional?"*

**Flexibilidade:** O nome da marca é **completamente editável pela interface** — você pode trocar para qualquer produto, serviço ou negócio sem precisar alterar uma linha de código.

---

## 👤 Usuário Principal

| Perfil | Como usa |
|--------|----------|
| **👨‍💼 Vendedor de campo** | Abre o app antes da visita, descreve a padaria e recebe sugestão de abordagem |
| **👩‍💼 Gestor de trade marketing** | Analisa a planilha de padarias e prioriza as visitas da semana |
| **🧑‍🎓 Estagiário / Novo vendedor** | Usa o simulador para treinar abordagens sem risco |
| **👨‍💻 Dono de padaria** | Entende os argumentos e diferenciais do produto |

---

## 🧩 Problema Resolvido

A força de vendas da HEINEKEN tem seu foco histórico em cerveja (bares, baladas). Isso cria uma lacuna no canal de padarias:

- **72.000 padarias** no Brasil, **15.000 só em SP**
- **<1% de market share** da FYS nesse canal
- Vendedor não consegue dar atenção consultiva a cada padaria
- Donos de padaria são conservadores — precisam de argumentos certeiros
- Objeções clássicas: preço, desconhecimento, hábito, espaço na geladeira, risco de estoque

**O Copiloto resolve isso** combinando inteligência artificial + base de conhecimento comercial para capacitar o vendedor com o melhor argumento no momento certo.

---

## 🤖 Abordagem

**Copiloto Inteligente com interface web (Streamlit)** — o vendedor interage via painéis e chat, a IA sugere abordagens, responde objeções e prioriza pontos de venda usando:

1. **RAG contextual** — toda resposta da IA é fundamentada na base de conhecimento da marca
2. **LLM via Groq** — modelo `llama-3.3-70b-versatile` para respostas rápidas e de alta qualidade (grátis!)
3. **Fallback inteligente** — se não houver API key, o app funciona com templates pré-definidos
4. **Base de conhecimento editável** — o usuário altera produtos, tom de voz e objeções pela própria interface

---

## ⚡ Funcionalidades

### 🔹 🎯 Painel de Priorização
- Upload de CSV com dados das padarias (ou use o modelo de exemplo)
- Algoritmo de scoring com 6 dimensões: faturamento, tráfego, concorrência, geladeira, perfil do dono, região
- Filtros por cidade, prioridade e pontuação mínima
- Destaque visual por prioridade (verde = Alta, laranja = Média, vermelho = Baixa)
- Mapa interativo quando há coordenadas geográficas

### 🔹 💬 Copiloto de Vendas
- Chat contextual: descreva o cenário e receba uma sugestão de abordagem pronta
- A IA considera o tom de voz da marca, os produtos recomendados e o perfil do cliente
- Gera roteiro passo a passo com argumentos, objeções esperadas e fechamento

### 🔹 🛡️ Gerenciador de Objeções
- 5 objeções mapeadas com 3 abordagens cada (tom da marca / factual / consultivo)
- Campo para digitar objeções personalizadas
- Respostas geradas pela IA com base na base de conhecimento + contexto do mercado

### 🔹 🎭 Simulador de Atendimento
- 4 cenários de cliente para treinar abordagem
- IA assume o papel do dono da padaria com feedback embutido
- Histórico completo da simulação

### 🔹 📊 Base de Conhecimento Editável 🔥
- **Diferencial do projeto:** o usuário edita diretamente pela interface:
  - Produtos e atributos
  - Tom de voz da marca
  - Objeções mapeadas
  - Perguntas frequentes
  - Contexto de mercado
  - Informações personalizadas (dados regionais, campanhas, preços)
- Ao salvar, a IA recarrega automaticamente o system prompt — sem deploy, sem reinício

---

## 📚 Base de Conhecimento

A IA é alimentada por **6 arquivos markdown** que funcionam como a memória de longo prazo do copiloto:

| Arquivo | Conteúdo | Exemplo |
|---------|----------|---------|
| `knowledge/produtos.md` | Portfólio, sabores, atributos, preço médio | "Laranja-Pera com 10% de suco vs 2,5% do mercado" |
| `knowledge/objecoes.md` | 5 objeções com 3 abordagens cada | "Preço alto → argumento FYS: 'A gente cobra a mais pra colocar menos açúcar e mais suco'" |
| `knowledge/tom-de-voz.md` | Guia de tom com DOs and DON'Ts | "NÃO use 'sinergia', 'alavancar resultados'. USE humor situacional" |
| `knowledge/perguntas-frequentes.md` | 10 perguntas reais com respostas | "Quem fabrica? → FYS é a caçula ousada do grupo HEINEKEN" |
| `knowledge/contexto-mercado.md` | Dados do mercado de padarias | "72k padarias, 15k em SP, <1% share, 48% dos consumidores querem menos açúcar" |
| `knowledge/custom.md` | Dados personalizados do usuário | Preços regionais, campanhas locais, táticas específicas |

---

## 💬 Exemplo de Uso

**Vendedor:** *"Tô indo numa padaria na zona norte de SP, o dono é velho guarda, só trabalha com Coca e Antárctica. Como abordo?"*

**Copiloto responde:**

> ### Sugestão de Abordagem
>
> **Cenário:** Padaria tradicional, perfil de dono conservador.
>
> 🎯 **Estratégia:** Respeito + Diferencial + Baixo Risco
>
> 1. **Abertura com respeito:**
>    *"Seu João, sei que o senhor tem anos de estrada e conhece o que vende. Não vim aqui pra te convencer do contrário."*
>
> 2. **Diferencial que quebra objeção:**
>    *"A FYS tem 50% menos açúcar — e 48% dos consumidores estão procurando isso. Não é moda, é o mercado mudando."*
>
> 3. **Fechamento sem risco:**
>    *"Leva um fardo de Guaraná da Amazônia pra testar. Se não girar em 15 dias, a gente troca. Zero risco pro senhor."*
>
> 4. **Gatilho FYS:**
>    *"E olha, não ser o número um tem suas vantagens — a gente se esforça mais pra agradar!"*
>
> **Produto recomendado:** Guaraná da Amazônia (mais vendido) + 1 fardo de Limão Siciliano Zero.
>
> **Objeção esperada:** "Marca desconhecida" → Responder com baixo risco + qualidade HEINEKEN.

---

## 🚀 Como Executar

### Pré-requisitos
- Python 3.11 ou superior
- Pip (gerenciador de pacotes)

### Passo a passo

```bash
# 1. Clone o repositório
git clone https://github.com/h-vivian1/Copiloto-de-Vendas.git
cd Copiloto-de-Vendas

# 2. Crie um ambiente virtual (recomendado)
python -m venv .venv

# No Windows:
.venv\Scripts\activate

# No Linux/Mac:
source .venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure a chave da API do Groq (OPCIONAL — sem ela o app funciona em modo offline)
# Copie o arquivo de exemplo e edite:
cp .env.example .env
# Edite o .env com sua chave: https://console.groq.com

# 5. Rode o app
streamlit run app.py
```

### Modo Offline x Modo IA

| Modo | Requisito | Experiência |
|------|-----------|-------------|
| 🟢 **IA Completa** | `GROQ_API_KEY` no `.env` | Respostas geradas pelo Llama 3.3 70B via Groq |
| 🟡 **Modo Offline** | Nenhum | Respostas template-based pré-definidas |

---

## 🌐 Deploy

### Streamlit Community Cloud (Grátis)

1. Faça o push do projeto para o GitHub
2. Acesse [share.streamlit.io](https://share.streamlit.io)
3. Conecte seu repositório
4. Em **Secrets**, adicione: `GROQ_API_KEY = "sua_chave_aqui"`
5. Pronto! Seu copiloto está online.

### Hugging Face Spaces (Grátis)

```bash
# Crie um Space em https://huggingface.co/new-space
# Escolha: "Streamlit"
# Faça o push:
git push https://huggingface.co/spaces/seu-usuario/copiloto-vendas main
```

---

## 🎨 Personalização

Uma das features mais poderosas do projeto é que **você não precisa saber programar para personalizar**:

### Pela interface (sem código)
1. Na sidebar, altere o **nome da marca** para qualquer produto/serviço
2. Na aba **Base de Conhecimento**, edite:
   - Produtos e atributos
   - Tom de voz (como a marca fala)
   - Objeções (quais resistências seus clientes têm)
   - FAQ (perguntas frequentes)
   - Dados do seu mercado
   - Informações personalizadas

### Pelos arquivos
Edite os arquivos em `knowledge/` diretamente — eles são carregados em tempo real.

---

## 🛠️ Tecnologias

| Tecnologia | Versão | Finalidade |
|------------|--------|------------|
| **Python** | 3.11+ | Linguagem principal |
| **Streamlit** | 1.32+ | Interface web interativa |
| **Groq API** | — | Inferência LLM ultrarrápida (Llama 3.3 70B) |
| **OpenAI SDK** | 1.14+ | Cliente compatível com API Groq |
| **Pandas** | 2.2+ | Análise de dados e scoring |
| **Python-dotenv** | 1.0+ | Gestão de variáveis de ambiente |

### Por que Groq?
- **Grátis** (taxa generosa de tokens/dia)
- **Ultrarrápido** (até 1.200 tokens/s no Llama 3.3 70B)
- **API compatível com OpenAI** — zero mudança de código
- **Modelo aberto** — sem vendor lock-in

---

## 📁 Estrutura do Projeto

```
copiloto-vendas/
├── app.py                          # Entry point do Streamlit
├── requirements.txt                # Dependências Python
├── .env.example                    # Template de variáveis de ambiente
├── .gitignore                      # Arquivos ignorados pelo Git
├── LICENSE                         # Licença MIT
├── README.md                       # Este arquivo 👋
├── .streamlit/
│   └── config.toml                 # Tema e config do Streamlit
├── src/
│   ├── __init__.py                 # Inicialização do módulo
│   ├── copilot.py                  # Orquestrador principal (SalesCopilot)
│   ├── knowledge_base.py           # Carregamento e consulta da base de conhecimento
│   ├── llm_client.py               # Cliente Groq/OpenAI com fallback
│   ├── prioritization.py           # Algoritmo de scoring de leads
│   ├── objection_handler.py        # Gerenciamento de objeções com IA
│   ├── message_generator.py        # Geração de mensagens comerciais
│   └── conversation_simulator.py   # Simulador de atendimento
├── knowledge/
│   ├── produtos.md                 # Portfólio de produtos
│   ├── objecoes.md                 # Catálogo de objeções
│   ├── tom-de-voz.md               # Guia de tom de voz
│   ├── perguntas-frequentes.md     # FAQ de clientes
│   ├── contexto-mercado.md         # Dados de mercado
│   └── custom.md                   # Informações personalizadas
├── data/
│   ├── padarias_exemplo.csv        # 20 padarias fictícias realistas
│   └── metricas_mercado.json       # Pesos e métricas do mercado
└── assets/
    └── demo_screenshot.png         # Screenshot do app
```

---

## 🔮 Melhorias Futuras

- [ ] **Integração com CRM real** (Salesforce, HubSpot) — dados reais de clientes
- [ ] **Enriquecimento geográfico** (IBGE, OpenStreetMap) — mapa com dados reais
- [ ] **App mobile** (Flutter/React Native) — vendedor em campo usa no celular
- [ ] **Fine-tuning** de modelo menor com dados reais de vendas
- [ ] **Dashboard gerencial** com KPIs de desempenho do time
- [ ] **Modo offline embarcado** com Llama.cpp no dispositivo
- [ ] **Detecção automática de objeções** por áudio (transcrição + IA)
- [ ] **Integração com WhatsApp** para respostas em tempo real
- [ ] **Exportação de PDF** com roteiro de visita
- [ ] **Histórico de visitas** com recomendações baseadas em resultados anteriores

---

## 📄 Licença

Distribuído sob licença MIT. Veja `LICENSE` para mais informações.

---

<div align="center">
  <sub>Projeto desenvolvido como desafio de portfólio na <strong>DIO (Digital Innovation One)</strong>.<br/>
  Base de conhecimento inspirada pela live <em>"FYS: Por Dentro Da Marca"</em> da HEINEKEN.</sub>
  <br/><br/>
  <a href="https://github.com/h-vivian1">🐙 GitHub</a>
</div>
