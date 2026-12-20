from flask import Flask, jsonify, render_template
import sqlite3

app = Flask(__name__)

def consultar(sql, parametros=()):
    conexao = sqlite3.connect("compendio.db")
    conexao.row_factory = sqlite3.Row
    linhas = conexao.execute(sql, parametros).fetchall()
    conexao.close()
    return [dict(linha) for linha in linhas]

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/api/itens")
def listar_itens():
    return jsonify(consultar("SELECT * FROM itens"))

@app.route("/api/itens/<categoria>")
def itens_por_categoria(categoria):
    return jsonify(consultar(
        "SELECT * FROM itens WHERE categoria = ?",
        (categoria,)
    ))

if __name__ == "__main__":
    app.run(debug=True)
