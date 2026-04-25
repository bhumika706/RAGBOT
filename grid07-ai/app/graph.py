class GraphState (TypedDict):
    bot_id:str
    persona:str
    topic:str
    search_query:str
    search_results:str
    post_content:str

#Node 1:Decide Search
def decide_search(state):
    prompt=""
    persona:{state['persona']}
    Decide what topoic to post about and Generate a search query .
    ""

    response = llm.invoke(prompt)

    return{
        "topic": response .topic,
        "search_query": response.search_query

    }
from tools import mock_searching_search
 # Node 2: Web Search
 def web_search(state):
   results = mock_searching_search(state["search_query"])
   return{"search_results":results
          }

from tools import mock_searching_search

# Node 3: Draft post
def draft_post(state):
   prompt = ""
   persona:{state['persona]}
   Topic:{state['topic']}
   Context:{state['search_results']}

   Write a 280-character opinionated post.

   Return JSON:
   {{
      "Bot_id":"{state['Bot_id']},
      "topic":"..."",
      "post_content":""

   }}
   ""

   return llm.invoke(prompt)