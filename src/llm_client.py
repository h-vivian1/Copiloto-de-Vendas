import os
import time
from dotenv import load_dotenv
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

load_dotenv()

class LLMClient:
    def __init__(self, system_prompt=""):
        self.system_prompt = system_prompt
        self.api_key = os.getenv("GROQ_API_KEY")
        
        if self.api_key and OpenAI is not None:
            self.client = OpenAI(
                api_key=self.api_key,
                base_url="https://api.groq.com/openai/v1"
            )
            self.mode = "api"
        else:
            self.client = None
            self.mode = "fallback"
            
    def generate_response(self, user_message, temperature=0.7):
        if self.mode == "api":
            try:
                response = self.client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "system", "content": self.system_prompt},
                        {"role": "user", "content": user_message}
                    ],
                    temperature=temperature,
                    max_tokens=800
                )
                return response.choices[0].message.content
            except Exception as e:
                # Fallback to local mode if API fails (timeout, rate limit, etc)
                print(f"Erro na API do Groq: {e}. Usando fallback.")
                return self._fallback_response(user_message)
        else:
            return self._fallback_response(user_message)
            
    def _fallback_response(self, user_message):
        """Modo offline template-based para quando não há API key"""
        time.sleep(1) # Simula delay de rede
        
        msg = user_message.lower()
        
        if "preço" in msg or "caro" in msg:
            return "*(Modo Offline)* Chefe, a gente cobra um pouquinho a mais pra poder colocar menos açúcar e mais suco na lata. Pensa bem: é R$ 3,19 numa lata que o seu cliente jovem bebe sem culpa. A margem é excelente!"
        elif "desconhecida" in msg or "ninguém conhece" in msg:
            return "*(Modo Offline)* Realmente, a gente não é o número um. Por isso a gente tem que se esforçar muito mais! Leva 2 fardos, se não girar a gente troca."
        elif "hábito" in msg or "costume" in msg or "coca" in msg or "antarctica" in msg:
            return "*(Modo Offline)* Hábito é igual ex: a gente acha que não vive sem, até provar algo muito melhor! O mercado mudou, o jovem quer 50% menos açúcar. Deixa a FYS na altura dos olhos e testa."
        elif "geladeira" in msg or "espaço" in msg:
            return "*(Modo Offline)* Sempre cabe mais um! Tirar aquele refri que tá vencendo desde o Natal não faz falta. Me dá só duas frentes de lata."
        elif "bom dia" in msg or "boa tarde" in msg or "olá" in msg:
            return "*(Modo Offline)* Opa, beleza? Como posso ajudar a bombar as vendas de FYS nessa padaria hoje?"
        else:
            return "*(Modo Offline)* Entendi o seu ponto. Como copiloto FYS, te recomendo focar no nosso diferencial: 50% menos açúcar e muito humor. Ofereça o Guaraná da Amazônia pra começar, o risco é baixíssimo pro dono da padaria!"
