# dashboard_vendas_correto.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def encontrar_arquivo_csv():
    """Encontra o arquivo CSV na pasta"""
    # Procurar por arquivos CSV
    for arquivo in os.listdir('.'):
        if arquivo.endswith('.csv'):
            print(f"📁 Arquivo CSV encontrado: {arquivo}")
            return arquivo
    
    # Se não encontrou, criar um
    print("❌ Nenhum CSV encontrado. Criando dados...")
    import projeto  # Importa e executa o outro script
    return 'vendas_loja.csv'

# dashboard_vendas.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import matplotlib.dates as mdates

# Configurar estilo profissional
plt.style.use('default')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 12

def criar_dashboard_completo():
    # Ler dados
    df = pd.read_csv('vendas_loja.csv')
    
    # Converter data para formato datetime
    df['data'] = pd.to_datetime(df['data_venda'], format='%d-%m-%Y')
    
    print("📊 CRIANDO DASHBOARD DE VENDAS")
    print("=" * 50)
    
    # Criar figura com subplots
    fig = plt.figure(figsize=(20, 16))
    
    # Layout do dashboard
    gs = fig.add_gridspec(3, 3)
    ax1 = fig.add_subplot(gs[0, 0])    # Total de vendas
    ax2 = fig.add_subplot(gs[0, 1])    # Ticket médio
    ax3 = fig.add_subplot(gs[0, 2])    # Vendas por vendedor
    ax4 = fig.add_subplot(gs[1, :])    # Evolução temporal
    ax5 = fig.add_subplot(gs[2, 0])    # Vendas por categoria
    ax6 = fig.add_subplot(gs[2, 1])    # Distribuição de valores
    ax7 = fig.add_subplot(gs[2, 2])    # Heatmap correlações
    
    # 1. TOTAL DE VENDAS (Card)
    total_vendas = df['valor_venda'].sum()
    ax1.text(0.5, 0.6, f'R$ {total_vendas:,.2f}', 
             ha='center', va='center', fontsize=24, fontweight='bold')
    ax1.text(0.5, 0.3, 'TOTAL DE VENDAS', 
             ha='center', va='center', fontsize=14)
    ax1.set_facecolor('#f8f9fa')
    ax1.spines['top'].set_visible(False)
    ax1.spines['right'].set_visible(False)
    ax1.spines['left'].set_visible(False)
    ax1.spines['bottom'].set_visible(False)
    ax1.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)
    
    # 2. TICKET MÉDIO (Card)
    ticket_medio = df['valor_venda'].mean()
    ax2.text(0.5, 0.6, f'R$ {ticket_medio:,.2f}', 
             ha='center', va='center', fontsize=24, fontweight='bold')
    ax2.text(0.5, 0.3, 'TICKET MÉDIO', 
             ha='center', va='center', fontsize=14)
    ax2.set_facecolor('#e9ecef')
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)
    ax2.spines['left'].set_visible(False)
    ax2.spines['bottom'].set_visible(False)
    ax2.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)
    
    # 3. VENDAS POR VENDEDOR (Bar Plot)
    vendas_vendedor = df.groupby('vendedor')['valor_venda'].sum().sort_values(ascending=False)
    bars = ax3.bar(vendas_vendedor.index, vendas_vendedor.values, color=sns.color_palette("Blues_d", len(vendas_vendedor)))
    ax3.set_title('Vendas por Vendedor', fontweight='bold', pad=20)
    ax3.tick_params(axis='x', rotation=45)
    ax3.set_ylabel('Valor (R$)')
    
    # Adicionar valores nas barras
    for bar in bars:
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height + 50,
                f'R$ {height:,.0f}', ha='center', va='bottom')
    
    # 4. EVOLUÇÃO TEMPORAL (Line Plot)
    vendas_diarias = df.groupby('data')['valor_venda'].sum()
    ax4.plot(vendas_diarias.index, vendas_diarias.values, marker='o', linewidth=2, markersize=4)
    ax4.set_title('Evolução Diária de Vendas', fontweight='bold', pad=20)
    ax4.set_ylabel('Valor de Vendas (R$)')
    ax4.xaxis.set_major_formatter(mdates.DateFormatter('%d/%m'))
    ax4.xaxis.set_major_locator(mdates.WeekdayLocator(interval=1))
    ax4.grid(True, alpha=0.3)
    
    # 5. VENDAS POR CATEGORIA (Pie Chart)
    vendas_categoria = df.groupby('categoria')['valor_venda'].sum()
    colors = sns.color_palette("pastel", len(vendas_categoria))
    wedges, texts, autotexts = ax5.pie(vendas_categoria.values, labels=vendas_categoria.index, 
                                      autopct='%1.1f%%', colors=colors, startangle=90)
    ax5.set_title('Distribuição por Categoria', fontweight='bold', pad=20)
    
    # 6. DISTRIBUIÇÃO DE VALORES (Box Plot)
    sns.boxplot(data=df, y='valor_venda', ax=ax6, color='lightblue')
    ax6.set_title('Distribuição dos Valores de Venda', fontweight='bold', pad=20)
    ax6.set_ylabel('Valor (R$)')
    
    # 7. HEATMAP DE CORRELAÇÕES (Seaborn)
    # Criar dados numéricos para correlação
    df_numeric = df.copy()
    df_numeric['categoria_num'] = df_numeric['categoria'].astype('category').cat.codes
    df_numeric['vendedor_num'] = df_numeric['vendedor'].astype('category').cat.codes
    
    correlation = df_numeric[['valor_venda', 'quantidade', 'categoria_num', 'vendedor_num']].corr()
    sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0, ax=ax7)
    ax7.set_title('Matriz de Correlação', fontweight='bold', pad=20)
    
    # Ajustar layout
    plt.tight_layout()
    plt.savefig('dashboard_vendas_completo.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("✅ Dashboard salvo como 'dashboard_vendas_completo.png'")
    
    # Métricas extras no console
    print(f"\n📈 MÉTRICAS PRINCIPAIS:")
    print(f"Total de Vendas: R$ {total_vendas:,.2f}")
    print(f"Ticket Médio: R$ {ticket_medio:,.2f}")
    print(f"Total de Registros: {len(df)}")
    print(f"Período: {df['data'].min().strftime('%d/%m/%Y')} - {df['data'].max().strftime('%d/%m/%Y')}")

# Executar dashboard
if __name__ == "__main__":
    criar_dashboard_completo()