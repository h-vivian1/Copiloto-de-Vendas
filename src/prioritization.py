import pandas as pd
import json
import os

def load_metrics(filepath="data/metricas_mercado.json"):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def calculate_potential_score(row, weights):
    score = 0.0

    # 1. Faturamento Estimado (Max 25 points)
    faturamento_norm = min(row['faturamento_estimado'] / 500000, 1.0)
    score += faturamento_norm * weights.get('faturamento', 0.25) * 100

    # 2. Tráfego Diário (Max 20 points)
    trafego_norm = min(row['trafego_diario'] / 2500, 1.0)
    score += trafego_norm * weights.get('trafego', 0.20) * 100

    # 3. Concorrentes (Max 20 points)
    concorrentes = str(row['concorrentes_presentes']).split(';')
    if row['concorrentes_presentes'] == 'Nenhum':
        concorrencia_score = 1.0
    elif len(concorrentes) == 1:
        concorrencia_score = 0.6
    else:
        concorrencia_score = 0.2
    score += concorrencia_score * weights.get('concorrencia', 0.20) * 100

    # 4. Geladeira Livre (Max 15 points)
    geladeira_score = 1.0 if row['tem_geladeira_livre'] else 0.0
    score += geladeira_score * weights.get('geladeira', 0.15) * 100

    # 5. Perfil do Dono (Max 10 points)
    perfil = str(row['perfil_dono']).lower()
    if perfil == 'novo':
        perfil_score = 1.0
    elif perfil == 'moderno':
        perfil_score = 0.8
    else:
        perfil_score = 0.3
    score += perfil_score * weights.get('perfil', 0.10) * 100

    # 6. Região (SP capital ganha bonus) (Max 10 points)
    regiao_score = 1.0 if row['cidade'].lower() == 'são paulo' else 0.5
    score += regiao_score * weights.get('regiao', 0.10) * 100

    return round(score, 1)

def assign_priority(score):
    if score >= 65:
        return "Alta"
    elif score >= 40:
        return "Média"
    else:
        return "Baixa"

def prioritize_leads(data="data/padarias_exemplo.csv"):
    if isinstance(data, pd.DataFrame):
        df = data
    else:
        if not os.path.exists(data):
            return pd.DataFrame()
        df = pd.read_csv(data)

    metrics = load_metrics()
    weights = metrics.get('pesos_priorizacao', {
        "faturamento": 0.25,
        "trafego": 0.20,
        "concorrencia": 0.20,
        "geladeira": 0.15,
        "perfil": 0.10,
        "regiao": 0.10
    })

    df['potencial_score'] = df.apply(lambda row: calculate_potential_score(row, weights), axis=1)
    df['prioridade'] = df['potencial_score'].apply(assign_priority)

    df = df.sort_values(by='potencial_score', ascending=False).reset_index(drop=True)
    return df
