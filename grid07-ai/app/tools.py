from langchain.tools import tool
  

@tool
def mock_searching_search(query:str)-> str:
    if "crypto" in query.lower():
        return "Bitcoin hits new all-time high..."
    elif "ai" in query.lower():
        return "New AI model disrupts software jobs..."
    return "No relevant nwes found"