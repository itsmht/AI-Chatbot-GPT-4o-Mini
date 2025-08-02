from langchain.chains import ConversationChain
from services.llm import llm
from chatbot.memory import memory

# Create the chatbot chain
conversation = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=True
)
