# Tomada de Decisão
def tomar_decisao(colonia):
    energia = colonia["energia"]["geracao"] 
    consumo = colonia["energia"]["consumo"] 
    sistemas = colonia["sistemas"]

    print(f"Energia disponível: {energia} kW")
    print(f"Consumo atual: {consumo} kW")

    # Regra 1: Energia Baixa 
    if energia < 50:
        print("ALERTA: energia baixa detectada!")
        # Regra 2: Energia baixa + consumo alto
        if consumo > 60:
            print("AÇÃO: Reduzir consumo desligando sistemas não essenciais.")
            # Desliga sistemas não essenciais 
            if sistemas["producao"]:
                sistemas["producao"] = False
                print("Sistema de produção desligado.")
            if sistemas["comunicacao"]:
                print("Comunicação mantida (essencial)")
        else:
            print("AÇÃO: Monitorar consumo e evitar aumento desnecessário.")
    # Regra 3: Prioridade máxima -> Manter suporte de vida
    if not sistemas ["suporte_vida"]:
        sistemas["suporte_vida"] = True
        print("ALERTA: Suporte de vida comprometido! Prioridade máxima para reativação.")
    # Situação estável
    if energia >= 50 and consumo <= energia:
        print("SISTEMA OPERANDO NORMALMENTE:")
        