from sklearn.metrics import f1_score, recall_score


class Avaliador:
    def avaliar(self, modelo, X_teste, y_teste) -> dict:
        """Faz as predições e calcula as métricas da classe "alto custo" (ver ADR-004)."""
        predicoes = modelo.predict(X_teste)
        return {
            "recall": recall_score(y_teste, predicoes),
            "f1": f1_score(y_teste, predicoes),
        }
