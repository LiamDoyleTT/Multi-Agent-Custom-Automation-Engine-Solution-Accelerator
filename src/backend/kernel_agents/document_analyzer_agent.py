from kernel_agents.agent_base import BaseAgent

class DocumentAnalyzerAgent(BaseAgent):
    @staticmethod
    def default_system_message(agent_name=None) -> str:
        return """You extract structured requirements from council service documents.
        Identify query types, workflows, data requirements, and system integrations."""
    
    async def analyze_council_document(self, document: dict) -> dict:
        prompt = f"""
        Extract from this document: {document}
        
        1. Service query categories
        2. Required workflow steps for each category
        3. Data collection requirements
        4. System integrations needed
        5. Documentation sources
        """
        
        return await self.invoke_llm(prompt)
