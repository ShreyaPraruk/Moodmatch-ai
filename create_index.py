from endee import Endee, Precision

client = Endee()

client.create_index(
    name="docs_index",   # ✅ SAME NAME EVERYWHERE
    dimension=384,
    precision=Precision.FLOAT32,
    space_type="cosine"
)

print("✅ Fresh index 'docs_index' created")
