from flask import Flask, request, jsonify, url_for
import itertools

app = Flask(__name__)

# In-memory store (resets on restart)
_notes = {}
_id_counter = 0          

@app.post("/notes")
def create_note():
    global _id_counter
    return "Not Implmemented"

@app.get("/notes/<int:id>")
def get_note(id: int):
    return "Not Implmemented"

@app.put("/notes/<int:id>")
def update_note(id: int):
    return "Not Implmemented"

if __name__ == "__main__":
    app.run(debug=True)
