import os 


def load_documents(tenant: str):
    folder_path = f"data/{tenant}"
    documents = []
    if not os.path.exists(folder_path):
        raise FileNotFoundError(f"Folder for tenant '{tenant}' not found.")
        return documents
    for filename in os.listdir(folder_path):
        filepath = os.path.join(folder_path, filename)
        if os.path.isfile(filepath):
            with open(filepath, 'r', encoding='utf-8') as file:
                content = file.read()
                documents.append({"filename": filename,
                    "content": content})
    return documents