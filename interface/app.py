import streamlit as st
import requests

st.title("Document Q&A")

api_key = st.selectbox(
    "Choisir un tenant"
    ["tenantA_key", "tenantB_key"]
)

question = st.text_input("Poser une question")

if st.button("Rechercher"):

    if not question:
        st.warning("Entrer une question")
    else:
        headers = {"X-API-KEY": api_key}

        try:
            response = requests.post(
                "http://127.0.0.1:8000/ask",
                headers=headers,
                params={"question": question}
            )

            data = response.json()

            if data.get("answer"):
                st.success("Réponse trouvée:")
                st.write(data["answer"])
                st.write("Source:", data["source"])
            else:
                st.error(data.get("message"))

        except:
            st.error("API not running")
