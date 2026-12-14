from sklearn.metrics import f1_score, recall_score


class Avaliador:
    def avaliar(self, modelo, X_teste, y_teste) -> dict:
        predicoes = modelo.predict(X_teste)
        return {
            "recall": recall_score(y_teste, predicoes),
            "f1": f1_score(y_teste, predicoes),
        }
