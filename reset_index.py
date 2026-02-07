from endee import Endee

client = Endee()

try:
    client.delete_index("docs_index")
    print("🗑️ Old index deleted")
except Exception as e:
    print("Index may not exist or already deleted")
