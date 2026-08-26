from flask import Flask, render_template, request, redirect, url_for
import random
import requests

app = Flask(__name__)
personagens = []
itens = []

@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')

@app.route('/cinvent', methods=['GET', 'POST'])
def limpinvent():
    if request.method == 'POST':
        itens.clear()
        return redirect(url_for('limpinvent'))
    return render_template('index.html')

@app.route('/cdic', methods=['GET', 'POST'])
def limppers():
    if request.method == 'POST':
        personagens.clear()
        return redirect(url_for('limppers'))
    return render_template('index.html')

@app.route('/personagem', methods=['GET', 'POST'])
def personagem():
    if request.method == 'POST':
        atpersonagem = {
            'tipo': request.form.get('tipo'),
            'nome': request.form.get('chave'),
            'classe': request.form.get('valor'),
            'nivel': request.form.get('nivel'),
            'forca': request.form.get('forca'),
            'agilidade': request.form.get('agilidade')
        }
        personagens.append(atpersonagem)
        return redirect(url_for('personagem'))
    return render_template('dicionario.html', status=personagens)



@app.route('/inventario', methods=['GET', 'POST'])
def inventario():
    if request.method == 'POST':
        itens.append(request.form.get('valor'))
        return redirect(url_for('inventario'))
    return render_template('vetor.html', status=itens)
        
@app.route('/inventario/randitem', methods=['GET', 'POST']) 
def randitem():
    if request.method == 'POST':
        all_itens_json = requests.get("https://www.dnd5eapi.co/api/equipment")
        if (all_itens_json.status_code == 200):
            all_itens = all_itens_json.json()
            itens_lista=all_itens['results']
            item = random.choice(itens_lista)
            full_item_tradu = requests.get(f"https://api.mymemory.translated.net/get?q={item['name']}&langpair=en|pt-br")
            if full_item_tradu.status_code == 200:
                full_item_tradu = full_item_tradu.json()
                item_tradu = full_item_tradu['responseData']['translatedText']
                itens.append(item_tradu)
            else:
                itens.append(item['name'])
            return redirect(url_for('inventario'))
    return render_template('vetor.html', status=itens)
@app.route('/search', methods=['GET', 'POST'])
def inventario():
    if request.method == 'POST':
        itens.append(request.form.get('valor'))
        return redirect(url_for('search'))
    return render_template('pesquisa.html', status=itens)

if __name__ == '__main__':
    app.run(debug=True)