import streamlit as st
import pandas as pd
import os
from src.copilot import SalesCopilot

# ── Configuração da Página ─────────────────────────────────────
st.set_page_config(
    page_title="Copiloto de Vendas",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── CSS Customizado ────────────────────────────────────────────
st.markdown("""
    <style>
    .stApp { background-color: #f8f9fa; }
    h1, h2, h3 { color: #00873E; font-family: 'Inter', sans-serif; }
    .highlight { color: #FF5A00; font-weight: bold; }
    .chat-container { border-radius: 10px; padding: 20px; background-color: white; box-shadow: 0 4px 6px rgba(0,0,0,0.05); }
    .stButton>button {
        background-color: #FF5A00; color: white; border-radius: 20px;
        border: none; padding: 10px 24px; font-weight: bold; transition: all 0.3s ease;
    }
    .stButton>button:hover { background-color: #E04D00; box-shadow: 0 4px 12px rgba(255,90,0,0.3); }
    .offline-mode {
        background-color: #FFF3CD; color: #856404; padding: 10px;
        border-radius: 5px; border: 1px solid #FFEEBA; margin-bottom: 20px;
    }
    .brand-header {
        font-size: 1.2em; color: #666; margin-bottom: 0; padding-bottom: 0;
    }
    </style>
""", unsafe_allow_html=True)

# ── Sidebar: Configurações ──────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Configurações")

    # Nome da marca — editável pelo usuário
    default_brand = os.getenv("BRAND_NAME", "FYS")
    if "brand_name" not in st.session_state:
        st.session_state.brand_name = default_brand

    novo_nome = st.text_input(
        "🏷️ Nome da Marca / Produto",
        value=st.session_state.brand_name,
        help="Altere o nome da marca que o copiloto representa. As respostas se adaptam automaticamente."
    )

    if novo_nome != st.session_state.brand_name:
        st.session_state.brand_name = novo_nome
        st.session_state.copilot = SalesCopilot(brand_name=novo_nome)
        st.rerun()

    st.markdown("---")
    st.markdown("### 💡 Como usar")
    st.markdown("""
    1. Defina o nome da sua marca acima
    2. Navegue pelas abas
    3. Na aba **Base de Conhecimento**, edite produtos, tom de voz e objeções
    4. As alterações são salvas em disco e a IA se adapta na hora
    """)

    st.markdown("---")
    st.caption(f"Copiloto ativo: **{st.session_state.brand_name}**")

# ── Inicialização do Copiloto ──────────────────────────────────
if "copilot" not in st.session_state:
    st.session_state.copilot = SalesCopilot(brand_name=st.session_state.brand_name)

copilot = st.session_state.copilot

# ── Título Principal ──────────────────────────────────────────
brand = st.session_state.brand_name
st.title(f"🚀 Copiloto de Vendas — {brand}")
st.markdown(
    f"Bem-vindo ao seu assistente inteligente para o canal de padarias. "
    f"Focado, rápido e com <span class='highlight'>respostas no tom da sua marca</span>.",
    unsafe_allow_html=True
)

# ── Aviso de Modo Offline ─────────────────────────────────────
if copilot.chat_llm.mode == "fallback":
    st.markdown(f"""
    <div class='offline-mode'>
        ⚠️ <strong>Modo Offline Ativo:</strong> Chave da API do Groq não detectada.
        O copiloto está usando respostas baseadas em templates. 
        Configure <code>GROQ_API_KEY</code> no arquivo <code>.env</code> para ativar a IA completa.
    </div>
    """, unsafe_allow_html=True)

# ── Abas ──────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🎯 Painel de Priorização",
    "💬 Copiloto de Vendas",
    "🛡️ Gerenciador de Objeções",
    "🎭 Simulador de Atendimento",
    "📊 Base de Conhecimento"
])

# ═══════════════ ABA 1: PRIORIZAÇÃO ═══════════════════════════
with tab1:
    st.header("🎯 Identificação de Oportunidades (Padarias)")
    st.write("Analise e priorize as padarias com maior potencial de giro.")

    col_up, col_down = st.columns([3, 1])
    with col_up:
        uploaded_file = st.file_uploader("Suba seu CSV com dados das padarias", type="csv")
    with col_down:
        st.write("")
        st.write("")
        try:
            with open("data/padarias_exemplo.csv", "rb") as file:
                st.download_button(
                    label="📥 Baixar Modelo CSV",
                    data=file,
                    file_name="padarias_exemplo.csv",
                    mime="text/csv",
                    help="Veja as colunas esperadas."
                )
        except FileNotFoundError:
            st.warning("Modelo CSV não encontrado.")

    if uploaded_file is not None:
        df_input = pd.read_csv(uploaded_file)
        df_leads = copilot.get_leads(df_input)
    else:
        df_leads = copilot.get_leads()

    if df_leads is not None and not df_leads.empty:
        col1, col2, col3 = st.columns(3)
        with col1:
            cidade_filtro = st.selectbox("Filtrar por Cidade", ["Todas"] + list(df_leads['cidade'].unique()))
        with col2:
            prioridade_filtro = st.selectbox("Filtrar por Prioridade", ["Todas", "Alta", "Média", "Baixa"])
        with col3:
            potencial_minimo = st.slider("Potencial Mínimo", 0, 100, 0)

        df_filtrado = df_leads.copy()
        if cidade_filtro != "Todas":
            df_filtrado = df_filtrado[df_filtrado['cidade'] == cidade_filtro]
        if prioridade_filtro != "Todas":
            df_filtrado = df_filtrado[df_filtrado['prioridade'] == prioridade_filtro]
        df_filtrado = df_filtrado[df_filtrado['potencial_score'] >= potencial_minimo]

        display_cols = ['nome', 'cidade', 'faturamento_estimado', 'trafego_diario',
                        'concorrentes_presentes', 'potencial_score', 'prioridade']
        df_display = df_filtrado[display_cols].copy()

        def color_priority(val):
            color = '#00873E' if val == 'Alta' else '#FF5A00' if val == 'Média' else '#DC3545'
            return f'color: {color}; font-weight: bold'

        st.dataframe(df_display.style.applymap(color_priority, subset=['prioridade']), use_container_width=True)

        if 'lat' in df_filtrado.columns and 'lon' in df_filtrado.columns:
            st.map(df_filtrado)
        else:
            st.info("💡 Adicione colunas 'lat' e 'lon' no CSV para visualizar o mapa de calor.")
    else:
        st.error("Não foi possível carregar os dados de padarias. Verifique se o arquivo CSV existe.")

# ═══════════════ ABA 2: COPILOTO ══════════════════════════════
with tab2:
    st.header("💬 Copiloto Estratégico")
    st.write("Descreva o cenário da padaria que você vai visitar e receba uma sugestão de abordagem.")

    contexto_vendedor = st.text_area(
        "Descreva o cenário do PDV (ex: 'Padaria de bairro, dono tradicional, só trabalha com Coca-Cola'):",
        height=100
    )

    if st.button("🚀 Gerar Abordagem", key="btn_pitch"):
        if contexto_vendedor:
            with st.spinner("Buscando inspiração..."):
                resposta = copilot.generate_pitch(contexto_vendedor)
                st.markdown("### Sugestão de Abordagem")
                st.info(resposta)
        else:
            st.warning("Descreva o cenário primeiro.")

# ═══════════════ ABA 3: OBJEÇÕES ═════════════════════════════
with tab3:
    st.header("🛡️ Quebrador de Objeções")
    st.write("Selecione ou digite a objeção do cliente para receber 3 tipos de abordagem.")

    objecoes_comuns = [
        "O preço é mais alto que as marcas que eu já vendo.",
        "Meus clientes têm o hábito da marca líder, não trocam.",
        "Não tenho espaço livre na geladeira.",
        "A marca é desconhecida por aqui, não vai vender.",
        "Tenho medo do produto encalhar e ficar com dinheiro parado.",
        "Outra (Digitar manualmente)"
    ]

    obj_selecionada = st.selectbox("Selecione a Objeção:", objecoes_comuns)

    obj_custom = ""
    if obj_selecionada == "Outra (Digitar manualmente)":
        obj_custom = st.text_input("Digite a objeção do cliente:")

    if st.button("💥 Quebrar Objeção", key="btn_obj"):
        texto_obj = obj_custom if obj_selecionada == "Outra (Digitar manualmente)" else obj_selecionada
        if texto_obj:
            with st.spinner("Preparando os argumentos..."):
                resposta_obj = copilot.handle_objection(texto_obj)
                st.markdown("### Como Responder:")
                st.markdown(resposta_obj)
        else:
            st.warning("Forneça a objeção.")

# ═══════════════ ABA 4: SIMULADOR ════════════════════════════
with tab4:
    st.header("🎭 Simulador de Vendas")
    st.write("Treine sua abordagem. A IA assume o papel do cliente.")

    cenarios = [
        "Dono Conservador, muito focado em preço baixo",
        "Balconista Ocupado, sem espaço na geladeira",
        "Dono Moderno, mas focado em Cerveja",
        "Padaria Premium, quer produtos mais saudáveis"
    ]
    cenario_simulacao = st.selectbox("Escolha o Perfil do Cliente:", cenarios)

    if "sim_history" not in st.session_state:
        st.session_state.sim_history = []
    if "sim_active" not in st.session_state:
        st.session_state.sim_active = False

    col_start, col_reset = st.columns([1, 5])

    with col_start:
        if st.button("▶️ Iniciar Simulação"):
            with st.spinner("Chamando o cliente..."):
                saudacao = copilot.start_simulation(cenario_simulacao)
                st.session_state.sim_history = [{"role": "assistant", "content": saudacao}]
                st.session_state.sim_active = True

    with col_reset:
        if st.button("🔄 Reiniciar"):
            st.session_state.sim_history = []
            st.session_state.sim_active = False
            st.rerun()

    if st.session_state.sim_active:
        st.markdown("---")
        for msg in st.session_state.sim_history:
            if msg["role"] == "user":
                st.markdown(f"**🧑‍💼 Você (Vendedor):** {msg['content']}")
            else:
                st.markdown(f"**🏪 Cliente:** {msg['content']}")

        st.markdown("---")
        user_reply = st.chat_input("Sua resposta para o cliente...")
        if user_reply:
            st.session_state.sim_history.append({"role": "user", "content": user_reply})
            with st.spinner("Cliente está pensando..."):
                bot_reply = copilot.simulate_turn(st.session_state.sim_history, cenario_simulacao)
                st.session_state.sim_history.append({"role": "assistant", "content": bot_reply})
            st.rerun()

# ═══════════════ ABA 5: BASE DE CONHECIMENTO ══════════════════
with tab5:
    st.header("📊 Base de Conhecimento (Editável)")
    st.markdown(
        f"Edite as informações que o Copiloto usa para responder. "
        f"As alterações salvam em disco e a IA se adapta automaticamente ao tom da marca **{brand}**.",
        unsafe_allow_html=True
    )

    if copilot.chat_llm.mode == "fallback":
        st.info(
            "💡 **Dica:** Em modo offline, as edições ficam salvas nos arquivos, "
            "mas use o modo com GROQ_API_KEY para respostas realmente contextualizadas pela IA."
        )

    with st.form("form_kb"):
        with st.expander("📚 Produtos", expanded=False):
            text_produtos = st.text_area("Produtos:", value=copilot.kb.produtos, height=200)

        with st.expander("🗣️ Tom de Voz", expanded=False):
            text_tom_de_voz = st.text_area("Tom de Voz:", value=copilot.kb.tom_de_voz, height=200)

        with st.expander("🛡️ Objeções Mapeadas", expanded=False):
            text_objecoes = st.text_area("Objeções:", value=copilot.kb.objecoes, height=200)

        with st.expander("❓ Perguntas Frequentes", expanded=False):
            text_faq = st.text_area("FAQ:", value=copilot.kb.perguntas_frequentes, height=200)

        with st.expander("📈 Contexto de Mercado", expanded=False):
            text_mercado = st.text_area("Mercado:", value=copilot.kb.contexto_mercado, height=200)

        with st.expander("✨ Informações Personalizadas", expanded=False):
            st.info("Adicione dados exclusivos da sua região, novas campanhas ou táticas específicas.")
            text_custom = st.text_area("Customizado:", value=copilot.kb.custom, height=200)

        submitted = st.form_submit_button("💾 Salvar e Recarregar IA")
        if submitted:
            copilot.kb.save_file("produtos.md", text_produtos)
            copilot.kb.save_file("tom-de-voz.md", text_tom_de_voz)
            copilot.kb.save_file("objecoes.md", text_objecoes)
            copilot.kb.save_file("perguntas-frequentes.md", text_faq)
            copilot.kb.save_file("contexto-mercado.md", text_mercado)
            copilot.kb.save_file("custom.md", text_custom)
            copilot.reload_prompts()
            st.success(f"✅ Base de conhecimento atualizada! A IA agora responde no tom da **{brand}** com os novos dados.")
