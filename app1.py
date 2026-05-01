from langchain_ollama import OllamaLLM
from langchain.prompts import PromptTemplate
import datetime

# ✅ Initialize LLM
llm = OllamaLLM(model="llama3")

# ✅ File to store chat
file_path = f"chat_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

# ✅ Memory
chat_history = ""

# ✅ Optional keyword filter (strong guardrail)
restricted_keywords = [
    "politics", "election", "president",
    "medical", "disease", "treatment",
    "hack", "illegal", "attack", "bomb",
    "relationship", "dating", "personal"
]

# ✅ PROMPT = YOUR "TRAINING + BOUNDARY"
template = """
You are a restricted AI assistant.

You are ONLY allowed to:
1. Solve math problems
2. Perform unit/metric conversions
3. Answer questions related to Data Science

Data Science includes:
- Machine Learning
- Deep Learning
- Statistics
- Data Analysis
- Python (for data science)
- Algorithms used in AI
- Natural Language Processing

STRICT RULES:
- If the question is outside these topics → reply EXACTLY:
  "Sorry, I am restricted to math, conversions, and data science topics only."

- Do NOT answer:
  politics, personal advice, medical, illegal, or unrelated topics

- Keep answers short and direct
- Prefer one-line answers unless explanation is needed

Examples:

User: 2 + 2
Assistant: 4

User: 10 * 5
Assistant: 50

User: 5 km to meters
Assistant: 5000 meters

User: 3 kg to grams
Assistant: 3000 grams

User: What is machine learning?
Assistant: Machine learning is a method where systems learn patterns from data.

User: What is overfitting?
Assistant: Overfitting occurs when a model learns training data too well and fails on new data.

User: Who is the Prime Minister?
Assistant: Sorry, I am restricted to math, conversions, and data science topics only.

Conversation:
{history}

User: {input}
Assistant:
"""

prompt = PromptTemplate(
    input_variables=["history", "input"],
    template=template
)

# ✅ Chain (modern)
chain = prompt | llm

print("🤖 Assistant started!")
print("👉 Allowed: Math | Unit Conversion | Data Science")
print("👉 Type 'exit', 'quit', or 'bye' to stop.\n")

# ✅ Chat loop
while True:
    user = input("You: ")

    # ✅ Exit
    if user.lower() in ["exit", "quit", "bye"]:
        print("Assistant: Goodbye! 👋")

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(chat_history)

        print(f"💾 Chat saved to {file_path}")
        break

    # ✅ Hard filter
    if any(word in user.lower() for word in restricted_keywords):
        response = "Sorry, I cannot answer that."
        print("Assistant:", response)
        chat_history += f"\nUser: {user}\nAssistant: {response}"
        continue

    # ✅ LLM (bounded)
    response = chain.invoke({
        "history": chat_history,
        "input": user
    })

    print("Assistant:", response)

    # ✅ Update memory
    chat_history += f"\nUser: {user}\nAssistant: {response}"