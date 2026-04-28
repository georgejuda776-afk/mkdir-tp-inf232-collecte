from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import os

app = Flask(__name__)
CSV_FILE ='/tmp/donnees_marche.csv'

# Création du fichier CSV s'il n'existe pas
if not os.path.exists(CSV_FILE):
    pd.DataFrame(columns=['Produit', 'Prix', 'Marche']).to_csv(CSV_FILE, index=False)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ajouter', methods=['POST'])
def ajouter():
    produit = request.form.get('produit')
    prix = float(request.form.get('prix'))
    marche = request.form.get('marche')
    
    df = pd.read_csv(CSV_FILE)
    nouveau = pd.DataFrame([[produit, prix, marche]], columns=['Produit', 'Prix', 'Marche'])
    pd.concat([df, nouveau]).to_csv(CSV_FILE, index=False)
    return redirect(url_for('analyse'))

@app.route('/analyse')
def analyse():
    df = pd.read_csv(CSV_FILE)
    stats = {
        'moyenne': round(df['Prix'].mean(), 2) if not df.empty else 0,
        'max': df['Prix'].max() if not df.empty else 0,
        'total': len(df)
    }
    return render_template('analyse.html', stats=stats, tables=[df.to_html(classes='table table-striped', index=False)])

if __name__ == '__main__':
    app.run(debug=True)