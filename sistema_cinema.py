class SistemaCinema:
    def vender_ingresso(self, idade_cliente, preco_base, assentos_ocupados, assento="A1"):
        # Refatoração 02.04: o método proc foi renomeado para vender_ingresso
        # e o código foi dividido em métodos menores.

        self.validar_dados_entrada(idade_cliente, preco_base, assentos_ocupados)
        self.validar_assento_disponivel(assento, assentos_ocupados)

        preco_final = self.calcular_desconto(idade_cliente, preco_base)

        assentos_ocupados.append(assento)

        return f"Finalizado: {preco_final}"

    def validar_dados_entrada(self, idade_cliente, preco_base, assentos_ocupados):
        # Programação defensiva 02.03: usamos cláusulas de guarda
        # para impedir que dados errados entrem no processamento.

        if not isinstance(idade_cliente, int):
            raise ValueError("A idade do cliente deve ser um número inteiro.")

        if idade_cliente < 0:
            raise ValueError("A idade do cliente não pode ser negativa.")

        if not isinstance(preco_base, (int, float)):
            raise ValueError("O preço da entrada deve ser um número.")

        if preco_base < 0:
            raise ValueError("O preço da entrada não pode ser negativo.")

        if not isinstance(assentos_ocupados, list):
            raise ValueError("Os assentos ocupados devem estar em uma lista.")

    def validar_assento_disponivel(self, assento, assentos_ocupados):
        # Programação defensiva 02.03: impede vender ingresso para assento ocupado.

        if assento in assentos_ocupados:
            raise ValueError("Assento indisponível.")

    def calcular_desconto(self, idade_cliente, preco_base):
        # Refatoração 02.04: extração de método.
        # A regra de desconto ficou separada para facilitar testes.

        if idade_cliente < 12:
            return preco_base * 0.5

        return preco_base
    
    # Ética profissional:
# Entregar um código sem tratamento de erros fere a ética profissional porque o sistema pode causar prejuízos financeiros ao cliente.
# Por exemplo, vender um assento já ocupado ou calcular um preço errado pode gerar perda de dinheiro, reclamações e falta de confiança no sistema.

# Além disso, sistemas sem validação podem abrir espaço para falhas de segurança e comportamento inesperado.
# O programador tem responsabilidade sobre a qualidade do código que entrega, principalmente quando esse código afeta usuários reais e operações financeiras.

# Técnica de Refatoração:
# Extração de Método (Extract Method)
# A lógica de cálculo de desconto foi removida do método principal
# e colocada no método calcular_desconto().
# Técnica de Refatoração:
# Renomeação (Rename Method / Rename Variable)
# proc -> vender_ingresso
# x -> idade_cliente
# y -> preco_base
# z -> assentos_ocupados