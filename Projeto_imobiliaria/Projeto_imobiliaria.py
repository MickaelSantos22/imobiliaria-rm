import csv

class Imovel:
    def __init__(self, tipo):
        self.tipo = tipo
        self.valor_mensal = 0
        self.valor_contrato = 2000

    def calcular_aluguel(self):
        if self.tipo == 1:
            self.valor_mensal = 700
            quartos = int(input("Quantos quartos (1 ou 2)? "))
            if quartos == 2:
                self.valor_mensal += 200

            garagem = input("Deseja garagem? (s/n): ")
            if garagem.lower() == 's':
                self.valor_mensal += 300

            criancas = input("Possui crianças? (s/n): ")
            if criancas.lower() == 'n':
                self.valor_mensal *= 0.95

        elif self.tipo == 2:
            self.valor_mensal = 900
            quartos = int(input("Quantos quartos (1 ou 2)? "))
            if quartos == 2:
                self.valor_mensal += 250

            garagem = input("Deseja garagem? (s/n): ")
            if garagem.lower() == 's':
                self.valor_mensal += 300

        elif self.tipo == 3:
            self.valor_mensal = 1200
            vagas = int(input("Quantas vagas (mínimo 2)? "))
            if vagas >= 2:
                self.valor_mensal += 250
                if vagas > 2:
                    self.valor_mensal += (vagas - 2) * 60

    def parcelar_contrato(self):
        parcelas = int(input("Parcelar contrato em até 5x. Quantas parcelas? "))
        if parcelas > 5:
            parcelas = 5
        return parcelas, self.valor_contrato / parcelas

    def gerar_csv(self):
        with open("orcamento_12_parcelas.csv", mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Parcela", "Valor Aluguel"])
            for i in range(1, 13):
                writer.writerow([i, f"{self.valor_mensal:.2f}"])

def main():
    print("=== IMOBILIÁRIA R.M ===")
    print("1 - Apartamento")
    print("2 - Casa")
    print("3 - Estúdio")

    tipo = int(input("Escolha o tipo: "))
    imovel = Imovel(tipo)

    imovel.calcular_aluguel()
    parcelas, valor_parcela = imovel.parcelar_contrato()

    print("\n--- RESULTADO ---")
    print(f"Aluguel mensal: R$ {imovel.valor_mensal:.2f}")
    print(f"Contrato: R$ {imovel.valor_contrato:.2f}")
    print(f"{parcelas}x de R$ {valor_parcela:.2f}")

    imovel.gerar_csv()
    print("Arquivo CSV gerado com sucesso!")

if __name__ == "__main__":
    main()
