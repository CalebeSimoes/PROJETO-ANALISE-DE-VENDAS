import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Gerar dados
np.random.seed(42)
datas = [datetime(2025, 1, 1) + timedelta(days=i) for i in range(90)]
categorias = ['Eletronicos', 'Moveis', 'Alimentos', 'Carros']

dados = []
for i in range(500):
    data = np.random.choice(datas)
    categoria = np.random.choice(categorias)
    valor = round(np.random.uniform(20, 500), 2)
    quantidade = np.random.randint(1, 5)
    
    dados.append({
        'data_venda': data.strftime('%d-%m-%Y'),
        'categoria': categoria,
        'valor_venda': valor,
        'quantidade': quantidade,  # Adicionei essa linha que estava faltando
        'vendedor': f'vendedor {np.random.randint(1, 6)}'
    })

# Criar DataFrame
df = pd.DataFrame(dados)

# Salvar em CSV - AQUI ESTÁ O QUE FALTAVA!
df.to_csv('vendas_loja.csv', index=False, encoding='utf-8')

# Mensagem de confirmação
print("✅ Arquivo 'vendas_loja.csv' criado com sucesso!")
print(f"📊 Total de registros: {len(df)}")
print(f"📁 Tamanho do arquivo: {len(df.to_csv(index=False))} bytes")
print("\n📋 Primeiras linhas do arquivo:")
print(df.head())