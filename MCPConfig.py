from autogen_ext.tools.mcp import StdioServerParams, McpWorkbench
from click import command


class MCPConfig:

    @staticmethod
    def get_sql_workbench():
        mysql_server_param = StdioServerParams(
            command= "C:\\Users\\viplo\\AppData\\Local\\Programs\\Python\\Python314\\Scripts\\uv",
            args= [
                "--directory",
                "C:\\Users\\viplo\\AppData\\Local\\Programs\\Python\\Python314\\Lib\\site-packages",
                "run",
                "mysql_mcp_server"
            ],
            env= {
                "MYSQL_HOST": "localhost",
                "MYSQL_PORT": "3306",
                "MYSQL_USER": "Admin",
                "MYSQL_PASSWORD": "jolly123",
                "MYSQL_DATABASE": "rahulshettyacademy"
            }
        )

        return McpWorkbench(server_params=mysql_server_param)

    @staticmethod
    def get_rest_api_workbench():
        rest_api_server_param = StdioServerParams(
            command= "node",
            args= [
                "C://Users//viplo//AppData//Roaming//npm//node_modules//dkmaker-mcp-rest-api//build//index.js"
            ],
            env = {
            "REST_BASE_URL": "https://rahulshettyacademy.com/",
            "HEADER_Accept": "application/json"
        }
        )

        return McpWorkbench(server_params=rest_api_server_param)

    @staticmethod
    def get_excel_workbench():
        excel_server_param = StdioServerParams(
            command="cmd",
            args= ["/c", "npx", "--yes", "@negokaz/excel-mcp-server"],
            env= {"EXCEL_MCP_PAGING_CELLS_LIMIT": "4000"}
        )
        return McpWorkbench(server_params=excel_server_param)

    @staticmethod
    def get_fileSystems_workbench():
        filesystems_server_param = StdioServerParams(
            command= "npx",
            args= ["-y",
        "@modelcontextprotocol/server-filesystem",
        "C:\\Users\\viplo\\Claude_Test_Files"]
        )
        return McpWorkbench(server_params=filesystems_server_param)