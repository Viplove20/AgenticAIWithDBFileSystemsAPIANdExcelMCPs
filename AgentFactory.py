from MCPConfig import MCPConfig
from autogen_agentchat.agents import AssistantAgent


class AgentFactory :
    def __init__(self, model_client):
        self.model_client = model_client
        self.mcp_config = MCPConfig()



    def create_database_agent(self, systemMessage):
        db_agent = AssistantAgent(name="DatabaseAgent",
                                  model_client=self.model_client,
                                  workbench= self.mcp_config.get_sql_workbench(),
                                  system_message=systemMessage)
        return db_agent

    def create_Rest_API_Agent(self, systemMessage):
        api_agent = AssistantAgent(name="APIAgent",
                                   model_client=self.model_client,
                                   workbench= [self.mcp_config.get_rest_api_workbench(),
                                               self.mcp_config.get_fileSystems_workbench()],
                                   system_message=systemMessage)
        return api_agent

    def create_ExcelAgent(self, systemMessage=None):
        excel_agent = AssistantAgent(name="ExcelAgent",
                                     model_client=self.model_client,
                                     workbench= self.mcp_config.get_excel_workbench(),
                                     system_message= systemMessage)
        return excel_agent

