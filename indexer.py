from whoosh.fields import Schema, TEXT
from whoosh.index import create_in
import os

schema = Schema(username=TEXT(stored=True), bio=TEXT(stored=True), platform=TEXT(stored=True))
if not os.path.exists("index"):
    os.mkdir("index")
ix = create_in("index", schema)
