from .llm_client import LLMClient

class ConversationSimulator:
    def __init__(self, knowledge_base, brand_name="FYS"):
        self.kb = knowledge_base
        self.brand_name = brand_name
        self.system_prompt = self.kb.get_full_context() + f"""
\n\nOBJETIVO ESPECÍFICO: Você é um Simulador de Cliente/Dono de Padaria.
O usuário (vendedor) vai interagir com você para treinar.
Você deve agir de acordo com o cenário especificado, levantando objeções típicas,
sendo um pouco resistente no início, mas podendo ser convencido se o vendedor usar bons argumentos
(especialmente os argumentos de menos açúcar, suco natural e rentabilidade).

Suas respostas devem ser CURTAS (como uma conversa real) e você deve SEMPRE dar
um pequeno feedback (oculto em um bloco [FEEDBACK: ...]) no final da sua resposta,
avaliando a abordagem do vendedor.
"""
        self.llm = LLMClient(system_prompt=self.system_prompt)

    def get_initial_greeting(self, scenario):
        prompt = f"Inicie a simulação. O cenário é: '{scenario}'. Diga a primeira frase do cliente para o vendedor."
        return self.llm.generate_response(prompt, temperature=0.8)

    def interact(self, history, scenario):
        conversa = f"Cenário atual: {scenario}\n\nHistórico:\n"
        for msg in history:
            role = "Vendedor" if msg["role"] == "user" else "Cliente (Você)"
            conversa += f"{role}: {msg['content']}\n"

        conversa += "\nResponda como o Cliente e inclua o [FEEDBACK: ...]."
        return self.llm.generate_response(conversa, temperature=0.8)
