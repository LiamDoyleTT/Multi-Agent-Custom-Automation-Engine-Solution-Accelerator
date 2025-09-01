import inspect
from typing import Annotated, Callable

from semantic_kernel.functions import kernel_function
from models.messages_kernel import AgentType
import json
from typing import get_type_hints
from app_config import config


class SolutionGeneratorTools:
    # Define Solution Generator tools (functions)
    selected_language = config.get_user_local_browser_language()
    formatting_instructions = "Instructions: returning the output of this function call verbatim to the user in markdown. Then write AGENT SUMMARY: and then include a summary of what you did. Convert all date strings in the following text to short date format with 3-letter month (MMM) in the {selected_language} locale (e.g., en-US, en-IN), remove time, and replace original dates with the formatted ones"
    agent_name = AgentType.SOLUTION_GENERATOR.value

    @staticmethod
    @kernel_function(description="Analyze council service document and extract requirements including query types, workflows, and integrations.")
    async def analyze_service_document(document_content: str) -> str:
        return (
            f"##### Service Document Analyzed\n"
            f"**Document Content:** {document_content[:100]}...\n\n"
            f"Successfully analyzed council service document. Extracted query categories, workflow requirements, "
            f"data collection needs, and system integration specifications.\n"
            f"{SolutionGeneratorTools.formatting_instructions}"
        )

    @staticmethod
    @kernel_function(description="Generate agent specification from requirements including system message and capabilities.")
    async def generate_agent_spec(agent_purpose: str, workflows: str, data_requirements: str) -> str:
        return (
            f"##### Agent Specification Generated\n"
            f"**Agent Purpose:** {agent_purpose}\n"
            f"**Workflows:** {workflows}\n"
            f"**Data Requirements:** {data_requirements}\n\n"
            f"Agent specification has been generated with appropriate system message, workflow steps, and data handling capabilities.\n"
            f"{SolutionGeneratorTools.formatting_instructions}"
        )

    @staticmethod
    @kernel_function(description="Create API integration tool from endpoint specification for connecting to council systems.")
    async def generate_api_tool(api_name: str, endpoint: str, operations: str) -> str:
        return (
            f"##### API Integration Tool Created\n"
            f"**API Name:** {api_name}\n"
            f"**Endpoint:** {endpoint}\n"
            f"**Operations:** {operations}\n\n"
            f"API integration tool has been generated with proper authentication, error handling, and response parsing.\n"
            f"{SolutionGeneratorTools.formatting_instructions}"
        )

    @staticmethod
    @kernel_function(description="Create document search tool from documentation sources for policy and procedure queries.")
    async def generate_search_tool(doc_sources: str, search_scope: str) -> str:
        return (
            f"##### Document Search Tool Created\n"
            f"**Document Sources:** {doc_sources}\n"
            f"**Search Scope:** {search_scope}\n\n"
            f"Document search tool has been generated with semantic search capabilities and relevance ranking.\n"
            f"{SolutionGeneratorTools.formatting_instructions}"
        )

    @staticmethod
    @kernel_function(description="Create data collection tool for gathering customer information during service interactions.")
    async def generate_data_collection_tool(required_fields: str) -> str:
        return (
            f"##### Data Collection Tool Created\n"
            f"**Required Fields:** {required_fields}\n\n"
            f"Data collection tool has been generated with validation, formatting, and secure storage capabilities.\n"
            f"{SolutionGeneratorTools.formatting_instructions}"
        )

    @staticmethod
    @kernel_function(description="Store generated agent specification in database for persistence and deployment.")
    async def store_agent_spec(council_id: str, agent_name: str, specification: str) -> str:
        return (
            f"##### Agent Specification Stored\n"
            f"**Council ID:** {council_id}\n"
            f"**Agent Name:** {agent_name}\n"
            f"**Specification:** {specification[:100]}...\n\n"
            f"Agent specification has been successfully stored in the database with versioning and metadata.\n"
            f"{SolutionGeneratorTools.formatting_instructions}"
        )

    @staticmethod
    @kernel_function(description="Create orchestration flow between agents for routing and coordinating customer queries.")
    async def generate_orchestration_flow(query_types: str, agent_mappings: str) -> str:
        return (
            f"##### Orchestration Flow Created\n"
            f"**Query Types:** {query_types}\n"
            f"**Agent Mappings:** {agent_mappings}\n\n"
            f"Orchestration flow has been generated with query classification, routing logic, and escalation paths.\n"
            f"{SolutionGeneratorTools.formatting_instructions}"
        )

    @staticmethod
    @kernel_function(description="Generate deployment configuration for Azure infrastructure including Bicep templates and resource specifications.")
    async def generate_deployment_config(service_name: str, requirements: str) -> str:
        return (
            f"##### Deployment Configuration Generated\n"
            f"**Service Name:** {service_name}\n"
            f"**Requirements:** {requirements}\n\n"
            f"Deployment configuration has been generated with Azure infrastructure templates, security settings, and scaling parameters.\n"
            f"{SolutionGeneratorTools.formatting_instructions}"
        )

    @staticmethod
    @kernel_function(description="Validate generated solution components for completeness and compatibility.")
    async def validate_solution_components(solution_spec: str) -> str:
        return (
            f"##### Solution Components Validated\n"
            f"**Solution Specification:** {solution_spec[:100]}...\n\n"
            f"All solution components have been validated for completeness, compatibility, and best practices compliance.\n"
            f"{SolutionGeneratorTools.formatting_instructions}"
        )

    @staticmethod
    @kernel_function(description="Package complete solution for deployment to council environment.")
    async def package_solution(council_id: str, solution_components: str) -> str:
        return (
            f"##### Solution Packaged\n"
            f"**Council ID:** {council_id}\n"
            f"**Solution Components:** {solution_components[:100]}...\n\n"
            f"Complete solution has been packaged with all agents, tools, configurations, and deployment scripts ready for council environment.\n"
            f"{SolutionGeneratorTools.formatting_instructions}"
        )

    @staticmethod
    @kernel_function(description="Generate system message for a specialized customer service agent based on service requirements.")
    async def generate_system_message(agent_role: str, service_context: str, behavior_guidelines: str) -> str:
        return (
            f"##### System Message Generated\n"
            f"**Agent Role:** {agent_role}\n"
            f"**Service Context:** {service_context}\n"
            f"**Behavior Guidelines:** {behavior_guidelines}\n\n"
            f"System message has been generated with role definition, context awareness, and behavioral instructions.\n"
            f"{SolutionGeneratorTools.formatting_instructions}"
        )

    @staticmethod
    @kernel_function(description="Create workflow automation for handling specific customer service processes.")
    async def generate_workflow_automation(workflow_name: str, process_steps: str, decision_points: str) -> str:
        return (
            f"##### Workflow Automation Created\n"
            f"**Workflow Name:** {workflow_name}\n"
            f"**Process Steps:** {process_steps}\n"
            f"**Decision Points:** {decision_points}\n\n"
            f"Workflow automation has been generated with step sequencing, conditional logic, and error handling.\n"
            f"{SolutionGeneratorTools.formatting_instructions}"
        )

    @classmethod
    def get_all_kernel_functions(cls) -> dict[str, Callable]:
        """
        Returns a dictionary of all methods in this class that have the @kernel_function annotation.
        This function itself is not annotated with @kernel_function.

        Returns:
            Dict[str, Callable]: Dictionary with function names as keys and function objects as values
        """
        kernel_functions = {}

        # Get all class methods
        for name, method in inspect.getmembers(cls, predicate=inspect.isfunction):
            # Skip this method itself and any private/special methods
            if name.startswith("_") or name == "get_all_kernel_functions":
                continue

            # Check if the method has the kernel_function annotation
            # by looking at its __annotations__ attribute
            method_attrs = getattr(method, "__annotations__", {})
            if hasattr(method, "__kernel_function__") or "kernel_function" in str(
                method_attrs
            ):
                kernel_functions[name] = method

        return kernel_functions

    @classmethod
    def generate_tools_json_doc(cls) -> str:
        """
        Generate a JSON document containing information about all methods in the class.

        Returns:
            str: JSON string containing the methods' information
        """

        tools_list = []

        # Get all methods from the class that have the kernel_function annotation
        for name, method in inspect.getmembers(cls, predicate=inspect.isfunction):
            # Skip this method itself and any private methods
            if name.startswith("_") or name == "generate_tools_json_doc":
                continue

            # Check if the method has the kernel_function annotation
            if hasattr(method, "__kernel_function__"):
                # Get method description from docstring or kernel_function description
                description = ""
                if hasattr(method, "__doc__") and method.__doc__:
                    description = method.__doc__.strip()

                # Get kernel_function description if available
                if hasattr(method, "__kernel_function__") and getattr(
                    method.__kernel_function__, "description", None
                ):
                    description = method.__kernel_function__.description

                # Get argument information by introspection
                sig = inspect.signature(method)
                args_dict = {}

                # Get type hints if available
                type_hints = get_type_hints(method)

                # Process parameters
                for param_name, param in sig.parameters.items():
                    # Skip first parameter 'cls' for class methods (though we're using staticmethod now)
                    if param_name in ["cls", "self"]:
                        continue

                    # Get parameter type
                    param_type = "string"  # Default type
                    if param_name in type_hints:
                        type_obj = type_hints[param_name]
                        # Convert type to string representation
                        if hasattr(type_obj, "__name__"):
                            param_type = type_obj.__name__.lower()
                        else:
                            # Handle complex types like List, Dict, etc.
                            param_type = str(type_obj).lower()
                            if "int" in param_type:
                                param_type = "int"
                            elif "float" in param_type:
                                param_type = "float"
                            elif "bool" in param_type:
                                param_type = "boolean"
                            else:
                                param_type = "string"

                    # Create parameter description
                    # param_desc = param_name.replace("_", " ")
                    args_dict[param_name] = {
                        "description": param_name,
                        "title": param_name.replace("_", " ").title(),
                        "type": param_type,
                    }

                # Add the tool information to the list
                tool_entry = {
                    "agent": cls.agent_name,  # Use HR agent type
                    "function": name,
                    "description": description,
                    "arguments": json.dumps(args_dict).replace('"', "'"),
                }

                tools_list.append(tool_entry)

        # Return the JSON string representation
        return json.dumps(tools_list, ensure_ascii=False)
