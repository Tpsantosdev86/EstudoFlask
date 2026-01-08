from flask import Flask, url_for, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("base.html", titulo='Home')


@app.route("/index")
def paguser():
    usuarios = [
        {"nome": "Genivaldo", "membro_ativo": True},
        {"nome": "Alice", "membro_ativo": False},
        {"nome": "Charlie", "membro_ativo": False},  
    ]
    return render_template("index.html", titulo='Usuários', usuarios=usuarios)



@app.route("/sobre")
def sobre():
    texto = [
        "Desenvolvedor Júnior, com conhecimentos em Banco de Dados PostgreSQL e MySQL, realizando consultas, joins e modelagem básica.",
        "Experiência com PHP, desenvolvendo funcionalidades simples e integração com banco de dados.",
        "Atua também com Python, aplicando lógica de programação e automações.",
        "Utilizando o Flask para criação de APIs e aplicações web básicas, seguindo boas práticas de desenvolvimento."
    ]
    return render_template("sobre.html",titulo='Pagina Info', texto=texto)


app.run(debug=True)