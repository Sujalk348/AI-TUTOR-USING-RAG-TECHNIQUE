The full Process of AI Tutor :
main.py is my main app file. It creates the Streamlit web page, takes the user’s question, and controls the full pipeline.

First it calls intent_classifier.py to check what kind of question it is – fact, explanation, steps, or importance.

Then it calls query_expander.py to turn the question into a better search query.

With this query it uses retriever.py to search the web, block dictionary sites, and use embeddings to rank which links are most relevant.

For the top links it calls web_scraper.py, which downloads each page, removes HTML, and gives clean text.

All this text goes into meaning_extractor.py, which breaks it into chunks and uses embeddings (from embedder.py) to find the best chunk for the definition, examples, and analysis.

These chunks go to summarizer.py, which uses a transformer model to turn them into short, easy explanations.

Finally, main.py displays three cards: a direct answer, real-world examples, and key analysis, plus a list of reference links.
<img width="1902" height="844" alt="Screenshot 2025-12-02 210117" src="https://github.com/user-attachments/assets/8fa19663-4c69-4309-8fdc-9099844c5a78" />
