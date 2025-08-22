pessoas = []

for i in range(1, 16):
    print(f"\nPessoa {i}:")

    while True:
        metros = input("Digite a altura em metros (ex: 1.75): ").strip().replace("," , ".")
        try:
            altura = float(metros)
            if 0.5 <= altura <= 3.0:
                break
            else:
                print("Altura fora do esperado (0.5m à 3.0m).")
        except ValueError:
            print("Altura não aceita, tente novamente.")

    while True:
        genero = input("Digite o seu gênero (M para Masculino / F para Feminino): ").strip().upper()
        if genero in ["M", "F"]:
            break
        else:
            print("Opção inválida. Digite M ou F.")

    pessoas.append({"altura": altura, "genero": genero})

alturas = [p["altura"] for p in pessoas]
maior_altura = max(alturas)
menor_altura = min(alturas)

alturas_masc = [p["altura"] for p in pessoas if p["genero"] == "M"]
media_m = sum(alturas_masc) / len(alturas_masc) if len(alturas_masc) > 0 else 0

qtd_f = sum(1 for p in pessoas if p["genero"] == "F")

print ("--- RESULTADOS ---")
print(f"A maior altura do grupo é:{maior_altura:.2f} m")
print(f"A menor altura do grupo é:{menor_altura:.2f} m")
if len(alturas_masc) > 0:
    print(f"A média de altura dos homens: {media_m:.2f}")
else:
    print(f"Não possui homens no grupo,logo não teve como calcular uma média.")
print(f"O número de mulheres: {qtd_f}")


