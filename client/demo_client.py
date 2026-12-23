
import asyncio
from dotenv import load_dotenv
from mcp_use import MCPAgent, MCPClient
from langchain_groq import ChatGroq
import os
from rich.pretty import pprint
os.environ["MCP_USE_ANONYMIZED_TELEMETRY"]="false"

load_dotenv()
def llmGroq():
    return ChatGroq(
        model= os.getenv("model"),
        api_key= os.getenv("API_KEY"),
        temperature=0.7        
    )

async def run():
    config_file="servers.json"
    client= MCPClient.from_config_file(config_file)
    agent= MCPAgent(llm=llmGroq(),
                    client=client,
                    additional_instructions="You are a helpful assistant. Response with tool output.",
                    memory_enabled=True
                    )
    print("\n===== Interactive MCP Chat =====\n")
    print("Type 'exit' or 'quit' to end conversation")
    print("Type clear to clear the conversation history")
    print("=====================================\n")
    server_names= client.get_server_names()
    await client.create_all_sessions()
    print(server_names)
    for server_name in server_names:
        print(f"Server:{server_name} Available Tools:\n")
        tools = await client.get_session(server_name).list_tools()
        print("="*30)
        for t in tools:
            print("Tool Name:", t.name, "Tool Title:", t.title)
            print("Tool Description:", t.description)
            print("Input Schema:")
            print(t.inputSchema)
            print("Output Schema:")
            print(t.outputSchema)
            print("Tool Annotations:")
            print(t.annotations)
            print("-"*20)
        print("="*30)
    try:
        while True:
            user_input= input("\nYou: ")
            if user_input.lower() in ['exit', 'quit']:
                print("Ending conversation...")
                break
            elif user_input.lower()=="clear":
                agent.clear_conversation_history()
                print("Conversation history cleared.")
                continue
            print("\nAssistant: ", end="", flush=True)
            try:
                response = await agent.run(user_input)
                print(response)
            except Exception as e:
                print(f"\nError:{e}")
    finally:
        print("cleaning")
        if client and client.sessions:
            sessions= client.get_all_active_sessions()
            for s in sessions:
                await client.close_session(server_name=s)
def main():
    asyncio.run(run())

if __name__=="__main__":
    main()



