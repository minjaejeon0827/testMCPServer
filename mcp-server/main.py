# 유튜브 MCP 개념 10분만에 이해하기 
# 참고 URL - https://youtu.be/-b0IEN4JAGE?si=9c6nKM_q6WG7cXlc

# 유튜브 MCP Server 10분만에 만들기
# 참고 URL - https://youtu.be/9ucmgQRVkwo?si=T56oWdi9sBT6vkX6
# 참고 URL - https://bcho.tistory.com/1471

# TODO: 아래 오류 메시지 출력시 PowerShell에서 uv 명령어를 인식하지 못하고 있다, 즉, uv 명령어가 설치되어 있지 않으므로 
#       PowerShell 터미널창에 pip install uv 명령어 입력 및 엔터키 쳐서 uv 설치 필요함. (2025.06.24 minjae)
# uv : 'uv' 용어가 cmdlet, 함수, 스크립트 파일 또는 실행할 수 있는 프로그램 이름으로 인식되지 않습니다. 이름이 정확한지 확인하고 경로가 포함된 경우 경로가 올바른지 검증한 다음 다  
# 시 시도하십시오.
# 위치 줄:1 문자:1
# + uv init mcp-server
# + ~~
#     + CategoryInfo          : ObjectNotFound: (uv:String) [], CommandNotFoundException
#     + FullyQualifiedErrorId : CommandNotFoundException

# uv 명령어 실행 순서 
# 1. uv init mcp-server
# 2. uv venv
# 3. .venv\Scripts\activate
# # Install dependencies (필요한 패키지 설치)
# 4 uv add "mcp[cli]"
# 참고 URL - https://bcho.tistory.com/1471 

# Claude Desktop 응용 프로그램 구성 json 파일("claude_desktop_config.json") 생성 방법 및 파일 위치
# 파일 위치 - "C:\Users\bhjeon\AppData\Roaming\Claude" 폴더 -> claude_desktop_config.json
# 참고 URL - https://datasciencebeehive.tistory.com/288


from mcp.server.fastmcp import FastMCP # Parameter is not strictly needed now, but good practice to keep if you add more complex params later

# Create the FastMCP instance with stdio transport
mcp = FastMCP()  # MCP 서버 객체 mcp 생성 (MCP 서버 만들기)

# Define the tool using the @mcp.tool() decorator
@mcp.tool()  # MCP 서버에서 지정할 툴, 제공할 툴을 @mcp.tool() 써서 정의.
def get_weather(city: str) -> str:
   """
   Returns weather of the city

   :param city: The city to get the weather for
   """
   return f"{city} weather is good"

# The tool is automatically added to the mcp instance by the decorator

# Run the server if the script is executed directly
if __name__ == "__main__":
   print("Starting MCP server...")
   mcp.run(transport="stdio")

# def main():
#     print("Hello from mcp-server!")


# if __name__ == "__main__":
#     main()
