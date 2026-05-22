# Função 1 - Análise de Energia 

def analisar_energia(colonia):
    geracao = colonia["energia"]["geracao"]
    consumo = colonia["energia"]["consumo"]
    reserva = colonia["energia"]["reserva"]
    
    print(f"Geração de energia: {geracao} kW")
    print(f"Consumo de energia: {consumo} kW")
    print(f"Reserva de energia: {reserva} kW")

    # Situaçao Crítica 
    if consumo > geracao:
        print("ALERTA: Consumo maior que geração! Risco de falha energética.")
        if reserva > 0:
            print("AÇÃO: Utilizar reserva de energia para compensar déficit.")
        else:
            print("AÇÃO: Reduzir consumo imediatamente para evitar falha total.")
    # Excesso de Energia
    elif geracao > consumo:
        print("STATUS: Geração excedente. Energia suficiente para operações e reserva.")
    # Equilíbrio Energético
    else:
        print("STATUS: Geração e consumo estão equilibrados. Monitoramento contínuo necessário.")