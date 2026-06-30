from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain.agents import create_agent, AgentType

# Configure the LLM to connect to LM Studio
llm = ChatOpenAI(
    model_name="gpt-3.5-turbo",
    temperature=0.7,
    openai_api_base="http://localhost:1234/v1",
    openai_api_key="fake",
)

# Define the get_price tool
@tool
def get_price(product: str, city: str) -> str:
    """
    Return a price table for the specified product in the specified city.
    """
    # Create a sub-agent that generates the price table
    sub_agent = create_agent(
        llm=llm,
        tools=[],
        agent_type=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION,
        system_message="You are a price lookup assistant. Provide a table with product, price, and store.",
        verbose=False,
    )
    # Invoke the sub-agent with a prompt to generate the table
    sub_output = sub_agent.invoke(
        {"input": f"Generate a price table for product '{product}' in city '{city}'."}
    )
    return sub_output["output"]

# Create the main shopping assistant agent
main_agent = create_agent(
    llm=llm,
    tools=[get_price],
    agent_type=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION,
    system_message="Ты помощник по планированию покупок",
    verbose=True,
)

# Run the agent with a sample query
if __name__ == "__main__":
    user_query = "Помоги составить список покупок: молоко, хлеб, яблоки. Я нахожусь в Казани."
    result = main_agent.invoke({"input": user_query})

    # Print intermediate steps (tool calls)
    print("\n=== Intermediate Steps ===")
    for step in result.get("intermediate_steps", []):
        print(step)

    # Print final output
    print("\n=== Final Output ===")
    print(result.get("output", ""))
