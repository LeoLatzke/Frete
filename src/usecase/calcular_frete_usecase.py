from domain.frete import Frete

class CalcularFreteUseCase:

    def __init__(self, repository):
        self.repository = repository

    def executar(self, peso, distancia, tipo_cliente):
        config = self.repository.obter_configuracoes()

        frete = Frete(peso, distancia, tipo_cliente, config)

        valor = frete.calcular()

        return {
            "valor_frete": valor
        }