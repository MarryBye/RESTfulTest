from flask import *
from os import path, listdir

app = Flask(__name__)
app.secret_key = "youre-secret-key"

files_path = path.join(app.root_path, 'static', 'files')

@app.route("/download/<string:filename>", methods=["POST"])
def download_page(filename: str):
    return send_file(path.join(files_path, filename), as_attachment=True)

@app.route("/get_files/", methods=["POST"])
def get_files():
    files = [file for file in listdir(files_path)]
    count = len(files)
    return jsonify({
        "count": count,
        "files": files
    })

app.run(debug=True)