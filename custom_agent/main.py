from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel
from dotenv import load_dotenv
import os 
from agents.run import RunConfig

load_dotenv()
api_key= os.getenv("GEMINI_API_KEY")
print("Gemini key:", api_key)


client= AsyncOpenAI(
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model= OpenAIChatCompletionsModel(
    model= "gemini-2.0-flash",
    openai_client=client
)
config= RunConfig(
    model=model,
    model_provider=client,
    tracing_disabled=True

)
# askquerry= input("what do you want me to answer?")
agent = Agent(
    name="hinaagent",
    instructions="you are a helpfull assistant, answer the user's querry .",
    model=model
)
def main():
    # while True:
    #     askquerry = input("\nWhat do you want me to answer? (type 'exit' to quit): ")
    #     if askquerry.lower() == "exit":
    #         print("Goodbye! 👋")
    #         break

        result = Runner.run_sync(agent, "what is human", run_config=config)
        print("\nAnswer:", result.final_output)

if __name__ == "__main__":
    main()          

