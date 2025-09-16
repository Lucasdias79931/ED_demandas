import pandas as pd
import os
import time
from matplotlib import pyplot as plt

here = os.path.abspath(os.path.dirname(__file__))

database_path = os.path.join(here, 'ai_assistant_usage_student_life.csv')

df = pd.read_csv(database_path)

print(df.head())

print(df.columns)





print("#######################  TEMPO DE ORDENAÇÂO POR SessionLengthMin CRESCENTE ######################")

startCrescente = time.time()

df = df.sort_values(by='SessionLengthMin', ascending=True)


endCrescente = time.time() - startCrescente

print(df.head())


print("#######################  TEMPO DE ORDENAÇÂO POR SessionLengthMin DECRESCENTE ######################")

start = time.time()

df = df.sort_values(by='SessionLengthMin', ascending=False)


end = time.time() - start

print(df.head())


times = [endCrescente, end]
labels = ['Crescente', 'Decrescente']

fig, ax = plt.subplots(figsize=(6, 4))
bars = ax.bar(labels, times, color=['#4CAF50', '#F44336'])
ax.set_ylabel('Tempo (segundos)')
ax.set_title('Comparação dos tempos de ordenação por SessionLengthMin')
ax.grid(axis='y', linestyle='--', alpha=0.3)


y_max = max(times) if max(times) > 0 else 1.0
for i, v in enumerate(times):
    ax.text(i, v + y_max * 0.02, f"{v:.6f} s", ha='center', va='bottom', fontsize=9)

fig_path = os.path.join(here, 'sort_times.png')
fig.tight_layout()
fig.savefig(fig_path, dpi=150)
print(f"Gráfico salvo em: {fig_path}")

#plt.show()



print("###################### describe do tempo de uso para cada level em cada disciplina########")
use_time_by_StudentLevel = df.groupby(['Discipline','StudentLevel'])['SessionLengthMin'].describe()

print(use_time_by_StudentLevel)





