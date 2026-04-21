class Frete:

    def __init__(self, peso, distancia, tipo_cliente, config):
        self.peso = peso
        self.distancia = distancia
        self.tipo_cliente = tipo_cliente
        self.config = config

    def validar(self):
        if self.peso is None or self.peso <= 0:
            raise ValueError("Peso inválido")

        if self.distancia is None or self.distancia <= 0:
            raise ValueError("Distância inválida")

        if self.tipo_cliente not in ["NORMAL", "VIP"]:
            raise ValueError("Tipo de cliente inválido")

    def calcular(self):
        self.validar()

        # valor base
        total = self.config["valor_base"]

        # cálculo por peso
        if self.peso <= 1:
            total += self.config["peso_ate_1"]
        elif self.peso <= 5:
            total += self.config["peso_ate_5"]
        else:
            total += self.config["peso_acima_5"]

        # cálculo por distância
        total += self.distancia * self.config["valor_por_km"]

        # desconto VIP
        if self.tipo_cliente == "VIP":
            total *= (1 - self.config["desconto_vip"])

        # valor mínimo
        if total < self.config["valor_minimo"]:
            total = self.config["valor_minimo"]

        return round(total, 2)