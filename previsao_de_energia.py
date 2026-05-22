# Previsão de Energia - Regressão Linear 
def prever_nergia(colonia, novo_vento):
    vento = colonia["clima"]["vento"]
    energia = [20, 25, 30] # valores históricos de geração de energia correspondentes aos ventos anteriores

    n = len(vento)

    #Cálculos das médias 
    media_vento = sum(vento) / n
    media_energia = sum(energia) / n
    
    # Cálculo do coeficiente angular (a)
    numerador = sum((vento[i] - media_vento) * (energia[i] - media_energia) for i in range(n))
    denominador = sum((vento[i] - media_vento) ** 2 for i in range(n))
    a = numerador / denominador

    # Cálculo do coeficiente linear (b)
    b = media_energia - a * media_vento

    # Previsão de energia para o novo vento
    previsao = a * novo_vento + b
    print(f"Vento atual: {novo_vento} m/s")
    print(f"Previsão de geração de energia: {previsao:.2f} kW")
    return previsao














