from kernel_agents.agent_base import BaseAgent

class ToolGeneratorAgent(BaseAgent):
    @staticmethod
    def default_system_message(agent_name=None) -> str:
        return """You generate Python functions dynamically from workflow specifications.
        Create API integration tools, data collection tools, and document search tools."""
    
    async def generate_tool_from_spec(self, tool_spec: dict) -> str:
        prompt = f"""
        Generate Python function for: {tool_spec}
        
        Create async function with:
        - Proper parameter types
        - Error handling
        - Return structured response
        
        Return executable Python code.
        """
        
        function_code = await self.invoke_llm(prompt)
        return self._validate_and_compile(function_code)
