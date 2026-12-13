# Projeto ML

Aplicacao Streamlit que treina uma regressao linear para estimar o preco de uma pizza a partir do diametro.

## Tecnologias

- Python
- Streamlit
- pandas
- scikit-learn
- Poetry

## Executar localmente

```bash
poetry install
poetry run streamlit run app.py
```

O aplicativo carregara os dados de `pizzas.csv` e exibira a previsao interativamente.

## Testes

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```
