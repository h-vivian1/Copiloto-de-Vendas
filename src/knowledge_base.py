import os

class KnowledgeBase:
    def __init__(self, base_dir="knowledge", brand_name=""):
        self.base_dir = base_dir
        self.brand_name = brand_name or "FYS"
        self.reload()

    def reload(self):
        self.produtos = self._load_file("produtos.md")
        self.objecoes = self._load_file("objecoes.md")
        self.tom_de_voz = self._load_file("tom-de-voz.md")
        self.perguntas_frequentes = self._load_file("perguntas-frequentes.md")
        self.contexto_mercado = self._load_file("contexto-mercado.md")
        self.custom = self._load_file("custom.md")

    def _load_file(self, filename):
        filepath = os.path.join(self.base_dir, filename)
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            return ""

    def save_file(self, filename, content):
        filepath = os.path.join(self.base_dir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        self.reload()

    def get_full_context(self):
        """Retorna o contexto completo para injetar no System Prompt do LLM."""
        return f"""
Você é um Assistente e Copiloto de Vendas da marca {self.brand_name} (grupo HEINEKEN), focado no canal de padarias.

Abaixo está a base de conhecimento oficial que você DEVE usar para todas as suas respostas.
Aja sempre de acordo com o Tom de Voz definido aqui.

=== TOM DE VOZ ===
{self.tom_de_voz}

=== PRODUTOS {self.brand_name.upper()} ===
{self.produtos}

=== CONTEXTO DE MERCADO ===
{self.contexto_mercado}

=== PRINCIPAIS OBJEÇÕES E COMO CONTORNÁ-LAS ===
{self.objecoes}

=== PERGUNTAS FREQUENTES (FAQ) ===
{self.perguntas_frequentes}

=== INFORMAÇÕES ADICIONAIS PERSONALIZADAS ===
{self.custom}

REGRAS:
1. NUNCA gere informações que contradigam essa base de conhecimento.
2. Responda SEMPRE no tom de voz da marca {self.brand_name} — bem-humorado, auto-irônico, sem jargões corporativos.
3. Se perguntarem algo fora da base, traga a conversa de volta para o portfólio com humor e jogo de cintura.
4. O objetivo é apoiar o vendedor, não substituí-lo.
"""
