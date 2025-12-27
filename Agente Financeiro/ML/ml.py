# Criando modelos de machine learning personalizados para previsões financeiras.
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pandas as pd
import numpy as np 

def treinar_modelo(dados: pd.DataFrame, alvo: str) -> RandomForestRegressor:
    X = dados.drop(columns=[alvo])
    y = dados[alvo]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    modelo = RandomForestRegressor(n_estimators=100, random_state=42)
    modelo.fit(X_train, y_train)
    
    return modelo

def prever(modelo: RandomForestRegressor, novos_dados: pd.DataFrame) -> np.ndarray:
    previsoes = modelo.predict(novos_dados)
    return previsoes

if __name__ == "__main__":
    # Exemplo de uso
    dados_exemplo = pd.DataFrame({
        'feature1': [1, 2, 3, 4, 5],
        'feature2': [5, 4, 3, 2, 1],
        'alvo': [10, 20, 30, 40, 50]
    })
    
    modelo_treinado = treinar_modelo(dados_exemplo, 'alvo')
    
    novos_dados_exemplo = pd.DataFrame({
        'feature1': [6, 7],
        'feature2': [0, -1]
    })
    
    previsoes = prever(modelo_treinado, novos_dados_exemplo)
    print("Previsões:", previsoes)