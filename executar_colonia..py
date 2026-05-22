# Objetivo: Controlar o fluxo completo do sistema.

def executar_colonia(colonia):
    print("=== INICIANDO SISTEMA DA COLÔNIA ===\n")
    
    # Análise de energia
    print(">> Análise de Energia")
    analisar_energia(colonia)
    print()
    
    # Tomada de decisão
    print(">> Tomada de Decisão")
    sistemas_atualizados = tomar_decisao(colonia)
    print()
    
    # Previsão de energia
    print(">> Previsão de Energia")
    novo_vento = 11  # valor de teste (pode vir de input depois)
    previsao = prever_energia(colonia, novo_vento)
    print()
    
    # Resultado final
    print(">> Estado final dos sistemas:")
    for sistema, status in sistemas_atualizados.items():
        print(f"{sistema}: {'ON' if status else 'OFF'}")
    
    print("\n=== SISTEMA FINALIZADO ===")
    