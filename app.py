from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@app.route(
    "/notes", methods=["POST"]
)
def create_note():
    data = request.get_json()
@app.route('/notes', methods=['POST'])
def create_note():
    data = request.get_json()
    if not data or 'content' not in data:
        return jsonify({'error': 'Bad request'}), 400
    # your existing logic to save the note
    if not data:
        return jsonify({"error": "Bad request"}), 400
    return jsonify({"message": "Note created"}), 201


if __name__ == "__main__":
    app.run(port=5000)