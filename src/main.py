from controller.frete_controller import FreteController
from usecase.calcular_frete_usecase import CalcularFreteUseCase
from repository.frete_repository import FreteRepository

repository = FreteRepository()
usecase = CalcularFreteUseCase(repository)
controller = FreteController(usecase)

request = {
    "peso": 6,
    "distancia": 500,
    "tipo_cliente": "VIP"
}

response = controller.calcular_frete(request)

print(response)