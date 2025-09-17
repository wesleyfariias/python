from fastapi import FastAPI, Query
import requests
import json


app = FastAPI()


@app.get('/api/hello')
def hello():
    ''' enpoint que exibe uma mensagem incrive '''
    return {"message": "Hello, World!"}


@app.get('/api/restaurantes/')
def get_restaurantes(restaurante: str | None = Query(None)):
    url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'

    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException as e:
        return {"Error": f"Falha na requisição: {e}"}

    if response.status_code == 200:
        dados_json = response.json()
        if restaurante is None:
            return {"Dados": dados_json}

        cardapio = []
        for item in dados_json:
            if item.get('Company') == restaurante:
                cardapio.append({
                    "item": item.get('Item'),
                    "price": item.get('price'),
                    "description": item.get('description')
                })

        if not cardapio:
            return {"Restaurante": restaurante, "Cardapio": [], "Mensagem": "Restaurante não encontrado"}

        return {"Restaurante": restaurante, "Cardapio": cardapio}
    else:
        return {"Error": f"{response.status_code} - {response.reason}"}
