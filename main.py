from flask import Flask, request, render_template_string
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Upload file</title>
</head>
<body>
    <h2>Chọn file để tải lên</h2>
    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="file">
        <br><br>
        <button type="submit">Upload</button>
    </form>
    {% if msg %}
        <p>{{ msg }}</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def upload():
    msg = ""
    if request.method == "POST":
        if "file" not in request.files:
            msg = "Không có file"
        else:
            f = request.files["file"]
            if f.filename == "":
                msg = "Chưa chọn file"
            else:
                path = os.path.join(UPLOAD_FOLDER, f.filename)
                f.save(path)
                msg = f"Đã upload: {f.filename}"
    return render_template_string(HTML_PAGE, msg=msg)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
