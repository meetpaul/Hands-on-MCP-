import os
from flask import Flask, request, jsonify
from whoosh.fields import Schema, TEXT, ID
from whoosh.index import create_in, open_dir
from whoosh.qparser import QueryParser

app = Flask(__name__)

schema = Schema(title=ID(stored=True), content=TEXT)
if not os.path.exists("indexdir"):
    os.mkdir("indexdir")
    ix = create_in("indexdir", schema)
    writer = ix.writer()
    for fname in os.listdir("docs"):
        with open(os.path.join("docs", fname), "r") as f:
            writer.add_document(title=fname, content=f.read())
    writer.commit()
else:
    ix = open_dir("indexdir")

@app.route('/searchDocs', methods=['POST'])
def search_docs():
    query_text = request.json.get("query")
    qp = QueryParser("content", schema=ix.schema)
    q = qp.parse(query_text)
    results_list = []
    with ix.searcher() as searcher:
        results = searcher.search(q, limit=5)
        for r in results:
            results_list.append({"title": r["title"]})
    return jsonify(results_list)

@app.route('/getDocContent', methods=['POST'])
def get_doc():
    filename = request.json.get("filename")
    try:
        with open(os.path.join("docs", filename), "r") as f:
            return jsonify({"content": f.read()})
    except FileNotFoundError:
        return jsonify({"error": "File not found"}), 404

if __name__ == "__main__":
    app.run(port=5000, debug=True)
