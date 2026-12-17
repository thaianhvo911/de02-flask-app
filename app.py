from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>De 02 - Cau 1: CI/CD Python Flask</h1>
    <p><b>Sinh vien:</b> Vo Thanh Thai Anh</p>
    <p><b>MSSV:</b> DH52300096 | <b>Lop:</b> D23_TH08</p>
    <p><b>Phien ban:</b> Version 2 - Auto Deploy OK!</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)