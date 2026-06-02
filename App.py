from flask import Flask, render_template, request
from flask_mysqldb import MySQL

app = Flask(__name__)

app.config['MYSQL_HOST']        = 'localhost'
app.config['MYSQL_USER']        = 'root'
app.config['MYSQL_PASSWORD']    = 'root'
app.config['MYSQL_DB']          = 'loja_roupa'

mysql = MySQL(app)


@app.route('/', methods=['GET', 'POST'])
def cadastrar():
    mensagem = None

    if request.method == 'POST':
        nome    = request.form['nome']
        marca   = request.form['marca']
        peca    = request.form['peca']
        tamanho = request.form['tamanho']
        cor     = request.form['cor']

        cur = mysql.connection.cursor()
        cur.execute("""
            INSERT INTO roupa (nome, marca, peca, tamanho, cor)
            VALUES (%s, %s, %s, %s, %s)
        """, (nome, marca, peca, tamanho, cor))
        mysql.connection.commit()
        cur.close()

        mensagem = 'Roupa cadastrada com sucesso!'

    return render_template('cadastro.html', mensagem=mensagem)

@app.route('/roupas')
def listar():
    nome    = request.args.get('nome', '')
    peca    = request.args.get('peca', '')
    tamanho = request.args.get('tamanho', '')

    query  = "SELECT * FROM roupa WHERE 1=1"
    params = []

    if nome:
        query += " AND nome LIKE %s"
        params.append(f'%{nome}%')
    if peca:
        query += " AND peca = %s"
        params.append(peca)
    if tamanho:
        query += " AND tamanho = %s"
        params.append(tamanho)

    cur = mysql.connection.cursor()
    cur.execute(query, params)
    roupas = cur.fetchall()
    cur.close()

    return render_template('roupas.html', roupas=roupas,
                           nome=nome, peca=peca, tamanho=tamanho)


if __name__ == '__main__':
    app.run(debug=True)