class FreteController:

    def __init__(self, usecase):
        self.usecase = usecase

    def calcular_frete(self, request):
        try:
            peso = request.get("peso")
            distancia = request.get("distancia")
            tipo_cliente = request.get("tipo_cliente")

            resultado = self.usecase.executar(peso, distancia, tipo_cliente)

            return {
                "status_code": 200,
                "data": resultado
            }

        except ValueError as e:
            return {
                "status_code": 400,
                "erro": str(e)
            }

        except Exception as e:
            return {
                "status_code": 500,
                "erro": str(e)
            }