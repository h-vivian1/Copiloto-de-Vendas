from .knowledge_base import KnowledgeBase
from .prioritization import prioritize_leads
from .objection_handler import ObjectionHandler
from .message_generator import MessageGenerator
from .conversation_simulator import ConversationSimulator
from .llm_client import LLMClient

class SalesCopilot:
    """Orquestrador central da aplicação Copiloto de Vendas"""
    def __init__(self, brand_name=""):
        self.brand_name = brand_name or "FYS"
        self.kb = KnowledgeBase(brand_name=self.brand_name)
        self.objection_handler = ObjectionHandler(self.kb, self.brand_name)
        self.message_generator = MessageGenerator(self.kb, self.brand_name)
        self.conversation_simulator = ConversationSimulator(self.kb, self.brand_name)
        self.chat_llm = LLMClient(system_prompt=self.kb.get_full_context())

    def reload_prompts(self):
        """Recarrega todos os prompts após alterações na base de conhecimento."""
        context = self.kb.get_full_context()
        self.objection_handler.system_prompt = context
        self.objection_handler.llm.system_prompt = context
        self.message_generator.system_prompt = context
        self.message_generator.llm.system_prompt = context
        self.conversation_simulator.system_prompt = context
        self.conversation_simulator.llm.system_prompt = context
        self.chat_llm.system_prompt = context

    def change_brand(self, new_brand):
        """Troca a marca e recarrega toda a base de conhecimento."""
        self.brand_name = new_brand
        self.kb = KnowledgeBase(brand_name=self.brand_name)
        self.objection_handler = ObjectionHandler(self.kb, self.brand_name)
        self.message_generator = MessageGenerator(self.kb, self.brand_name)
        self.conversation_simulator = ConversationSimulator(self.kb, self.brand_name)
        self.chat_llm = LLMClient(system_prompt=self.kb.get_full_context())

    def get_leads(self, data="data/padarias_exemplo.csv"):
        return prioritize_leads(data)

    def chat(self, message):
        return self.chat_llm.generate_response(message)

    def handle_objection(self, objection):
        return self.objection_handler.handle_objection(objection)

    def generate_pitch(self, context):
        return self.message_generator.generate_pitch(context)

    def start_simulation(self, scenario):
        return self.conversation_simulator.get_initial_greeting(scenario)

    def simulate_turn(self, history, scenario):
        return self.conversation_simulator.interact(history, scenario)
