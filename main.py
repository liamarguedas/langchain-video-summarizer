from source.agent import Agent
from source.tool import get_video_transcription
from source.system import load_system_prompt
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage
import sys


def main():

    video = sys.argv[1]

    llm = ChatOpenAI(model="gpt-4.1", temperature=0.90)

    instance = Agent(llm=llm)

    instance.add_tool(get_video_transcription)
    instance.add_system_prompt(load_system_prompt())

    agent = instance.create()

    response = agent.invoke({"messages": HumanMessage(video)})

    print(response["messages"][-1].content)


if __name__ == "__main__":
    main()
