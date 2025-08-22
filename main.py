# * * * * * * * * * * * * * * *
# * MLP *
# * * * * * * * * * * * * * * *
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
from sklearn.neural_network import MLPClassifier
# * * * * * * * * * * * * * * *
# * Programa Principal *
# * * * * * * * * * * * * * * *
# Carrega o conjunto de dados Iris
# 150 flores de íris
# três espécies diferentes (0, 1 e 2)
iris = load_iris()
X, y = iris.data, iris.target
# Divide os dados em conjuntos de treinamento e teste
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,
random_state=10)
# Inicializa o classificador Redes Neurais Artificiais
clf = MLPClassifier()
# Treina o classificador com os dados de treinamento
clf.fit(X_train, y_train)

# Realiza previsões nos dados de teste
y_pred = clf.predict(X_test)
print("Y-Predict")
print(y_pred)
print("Y-Test")
print(y_test)
# Avalia a precisão do modelo
accuracy = accuracy_score(y_test, y_pred)
print("Precisão do modelo:", accuracy)

# Sumário da MLP treinada
print("Número de camadas:", clf.n_layers_)
print("Número de neurônios por camada:", [coef.shape[0] for coef in clf.coefs_] + [clf.coefs_[-1].shape[1]])
print("Função de ativação:", clf.activation)
print("Número máximo de iterações:", clf.max_iter)
print("Número de iterações realizadas:", clf.n_iter_)
print("Pesos da primeira camada:\n", clf.coefs_[0])
print("Bias da primeira camada:\n", clf.intercepts_[0])
