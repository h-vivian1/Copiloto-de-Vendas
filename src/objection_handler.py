from .llm_client import LLMClient

class ObjectionHandler:
    def __init__(self, knowledge_base, brand_name="FYS"):
        self.kb = knowledge_base
        self.brand_name = brand_name
        self.system_prompt = self.kb.get_full_context() + f"""
\n\nOBJETIVO ESPECÍFICO: Você é o Gerenciador de Objeções.
O usuário enviará uma objeção de um dono de padaria.
Você deve categorizar essa objeção e retornar 3 abordagens EXATAMENTE neste formato markdown:

### Categoria Identificada: [Categoria]

**A) Tom da Marca (Humor/Leveza):**
[Sua resposta aqui no tom {self.brand_name}]

**B) Tom Factual (Dados/Lógica):**
[Sua resposta aqui]

**C) Tom Consultivo (Parceria/Negócio):**
[Sua resposta aqui]
"""
        self.llm = LLMClient(system_prompt=self.system_prompt)

    def handle_objection(self, objection_text):
        prompt = f"O dono da padaria levantou a seguinte objeção: '{objection_text}'. Gere as 3 abordagens."
        return self.llm.generate_response(prompt, temperature=0.7)
