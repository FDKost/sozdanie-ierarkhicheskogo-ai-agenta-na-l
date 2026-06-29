# Hierarchical AI Agent with LangChain

This project demonstrates how to build a hierarchical AI agent using **LangChain 1.x** that connects to a local LM Studio instance.  
The main agent helps plan a shopping list and uses a sub‑agent (via a tool) to fetch prices for each product.

## Prerequisites

- Python 3.10 or newer
- A running LM Studio instance exposing an OpenAI‑compatible endpoint at `http://localhost:1234/v1`.  
  (You can start LM Studio with the default settings or change the port accordingly.)

## Installation

```bash
# Create a virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate   # On Windows use `.venv\Scripts\activate`

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

The script will:

1. Create a `ChatOpenAI` wrapper pointing to the LM Studio endpoint.
2. Define a `get_price` tool that internally spawns a sub‑agent to generate a price table.
3. Build the main shopping assistant agent with the tool.
4. Run the agent on a sample query and print all intermediate tool calls and the final answer.

You should see output similar to:

```
=== Intermediate Steps ===
Tool: get_price
Arguments: {'product': 'молоко', 'city': 'Казань'}
Output: | Продукт | Цена (руб.) | Магазин |
|--------|-------------|---------|
| молоко | 50          | Магазин A |

...

=== Final Output ===
Список покупок:
- молоко: 50 руб. (Магазин A)
- хлеб: 30 руб. (Магазин B)
- яблоки: 40 руб. (Магазин C)
```

Feel free to modify the `user_query` in `main.py` or integrate the agent into a larger application.

## License

MIT License
