# Aplicação de Redes Neurais Artificiais MLP no Conjunto de Dados Iris

Este projeto implementa e analisa uma **rede neural artificial do tipo Multilayer Perceptron (MLP)** para classificação de espécies de flores do **conjunto de dados Iris**.  
O modelo foi desenvolvido em **Python** utilizando a biblioteca **scikit-learn**.

---

## 📂 Estrutura do Projeto

- `main.py` → Script principal que carrega os dados, treina a rede neural e exibe os resultados.

---

## 🚀 Tecnologias Utilizadas

- Python 3.8+
- scikit-learn
- NumPy

---

## 📊 Descrição do Modelo

- **Camada de entrada**: 4 neurônios (características morfológicas das flores).
- **Camada oculta**: definida automaticamente pelo `MLPClassifier` (padrão = 100 neurônios).
- **Camada de saída**: 3 neurônios (representando as espécies *Setosa*, *Versicolor* e *Virginica*).
- **Função de ativação**: ReLU.
- **Treinamento**: realizado sobre 80% dos dados, com 20% destinados a teste.
- **Métrica de avaliação**: acurácia.

---

## 📈 Resultados Esperados

- Acurácia média: **~96%** (pode variar conforme `random_state`).
- Exibição dos seguintes parâmetros:
  - Número de camadas.
  - Neurônios por camada.
  - Função de ativação.
  - Iterações realizadas.
  - Pesos e bias da primeira camada.

---

## 🔧 Como Executar

Clone este repositório:

```bash
git clone https://github.com/vitor-souza-ime/mlp.git
cd mlp
````

Crie e ative um ambiente virtual (opcional, mas recomendado):

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o script principal:

```bash
python main.py
```

---

## 📦 Dependências

As principais dependências são:

```txt
scikit-learn
numpy
```

Se desejar, você pode instalar manualmente:

```bash
pip install scikit-learn numpy
```

---

## 📘 Referência

* Conjunto de dados: [Iris Dataset - UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/iris)
* Documentação: [scikit-learn MLPClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.neural_network.MLPClassifier.html)

---

Você quer que eu também monte o `requirements.txt` correspondente ao projeto para incluir no repositório?
```
