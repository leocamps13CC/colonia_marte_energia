# Sistema de Colônia 

colonia = {
    "energia": {
        "geracao": 40,
        "consumo": 70,
        "reserva": 20
    },
    "clima": {
        "vento": [8, 10, 12],
        "temperatura": -60
    },
    "sistemas": {
        "suporte_vida": True,
        "comunicacao": True,
        "producao": False
    },
    "modulos": [
        {"nome": "HAB-01", "combustivel": 78, "massa": 1200, "ETA": 15, "prioridade": "alta"},
        {"nome": "ENE-01", "combustivel": 65, "massa": 1500, "ETA": 10, "prioridade": "alta"},
        {"nome": "AGR-01", "combustivel": 70, "massa": 1000, "ETA": 20, "prioridade": "alta"},

        {"nome": "SUP-01", "combustivel": 60, "massa": 9000, "ETA": 18, "prioridade": "média"},
        {"nome": "COM-01", "combustivel": 55, "massa": 8000, "ETA": 22, "prioridade": "média"},
        {"nome": "CON-01", "combustivel": 50, "massa": 11000, "ETA": 25, "prioridade": "média"},

        {"nome": "ROB-01", "combustivel": 48, "massa": 7000, "ETA": 30,"prioridade": "baixa"},
        {"nome": "NAV-01", "combustivel": 52, "massa": 6000, "ETA": 28, "prioridade": "baixa"},
        {"nome": "REC-01", "combustivel": 45, "massa": 7500,"ETA": 35,"prioridade": "baixa"}, 
        {"nome": "SEC-01", "combustivel": 58, "massa": 8500, "ETA": 27, "prioridade": "baixa"}
    ]
}
