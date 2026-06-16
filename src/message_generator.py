from .llm_client import LLMClient

class MessageGenerator:
    def __init__(self, knowledge_base, brand_name="FYS"):
        self.kb = knowledge_base
        self.brand_name = brand_name
        self.system_prompt = self.kb.get_full_context() + f"""
\n\nOBJETIVO ESPECÍFICO: Você é um gerador de mensagens comerciais.
O vendedor vai te descrever uma padaria ou um cenário.
Você deve gerar um roteiro de abordagem prático e rápido, usando o tom de voz da marca {self.brand_name} (divertido, sagaz, sem jargões corporativos).
Sugira também quais sabores focar e por quê.
"""
        self.llm = LLMClient(system_prompt=self.system_prompt)

    def generate_pitch(self, context_text):
        prompt = f"Preciso de uma sugestão de abordagem para o seguinte cenário: {context_text}"
        return self.llm.generate_response(prompt, temperature=0.7)
