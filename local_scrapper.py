
import streamlit as st
from scrapegraphai.graphs import SmartScraperGraph

st.title("Web Scrapping AI Agent 🕵️‍♂️")
st.caption("This app allows you to scrape a website using Llama 3.2")


graph_config = {
    "llm": {
        "model": "ollama/llama3.2",
        "temperature": 0,
        "format": "json", 
        "base_url": "http://localhost:11434",  
    },
    "embeddings": {
        "model": "ollama/nomic-embed-text",
        "base_url": "http://localhost:11434",  #based on your default config
    },
    "verbose": True,
}

url = st.text_input("Enter the URL of the website you want to scrape")
user_prompt = st.text_input("What you want the AI agent to scrape from the website?")

smart_scraper_graph = SmartScraperGraph(
    prompt=user_prompt,
    source=url,
    config=graph_config
)

if st.button("Scrape"):
    result = smart_scraper_graph.run()
    st.write(result)
