from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

llm = ChatGroq(model="llama-3.1-8b-instant", api_key=GROQ_API_KEY)

# name_prompt = PromptTemplate(
#     input_variables=["cuisine"],
#     template="I want to open a restaurant for {cuisine} food. Suggest a fancy name for this."
# )

# items_prompt = PromptTemplate(
#     input_variables=["restaurant_name"],
#     template="Suggest some menu items for {restaurant_name}. Return it as a comma separated string."
# )

name_prompt = PromptTemplate(
    input_variables=["cuisine"],
    template="""
Suggest ONLY ONE fancy restaurant name for {cuisine} cuisine.
Return ONLY the name.
"""
)

items_prompt = PromptTemplate(
    input_variables=["restaurant_name"],
    template="""
Suggest 8 food menu items for a restaurant named "{restaurant_name}".
Return ONLY a comma separated list.
"""
)

name_chain = name_prompt | llm | StrOutputParser()
items_chain = items_prompt | llm | StrOutputParser()


def generate_restaurant_name_and_items(cuisine):
    restaurant_name = name_chain.invoke({"cuisine": cuisine})
    print("rest===",restaurant_name)
    menu_items = items_chain.invoke({"restaurant_name": restaurant_name})
    print("menu items ===",menu_items)
    return {
        "restaurant_name": restaurant_name.strip(),
        "menu_items": menu_items.strip()
    }


if __name__ == "__main__":
    print(generate_restaurant_name_and_items("Italian"))
