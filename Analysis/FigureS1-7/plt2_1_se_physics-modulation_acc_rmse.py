import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl

metric = np.load('se_physics-modulation_acc_rmse.npz')
PSTGMamba_acc = metric['PSTGMamba_acc']
PSTGMamba_rmse = metric['PSTGMamba_rmse']
PSTGMamba_AdvOnly_acc = metric['PSTGMamba_AdvOnly_acc']
PSTGMamba_AdvOnly_rmse = metric['PSTGMamba_AdvOnly_rmse']
PSTGMamba_DiffOnly_acc = metric['PSTGMamba_DiffOnly_acc']
PSTGMamba_DiffOnly_rmse = metric['PSTGMamba_DiffOnly_rmse']
STGMamba_acc = metric['STGMamba_acc']
STGMamba_rmse = metric['STGMamba_rmse']
PSTGMamba_mean_acc = metric['PSTGMamba_mean_acc']
PSTGMamba_mean_rmse = metric['PSTGMamba_mean_rmse']

# plot
plt.rcParams['font.family'] = 'Times New Roman'
mpl.rcParams['mathtext.fontset'] = 'custom'
mpl.rcParams['mathtext.rm'] = 'Times New Roman'
mpl.rcParams['mathtext.it'] = 'Times New Roman:italic'
mpl.rcParams['mathtext.bf'] = 'Times New Roman:bold'
plt.rcParams['font.size'] = '9'

fig = plt.figure(figsize=(10, 3))
ax1 = fig.add_subplot(1, 2, 1)
ax1.set_title(r'$\bf{(a)}$', loc='left')
ax1.plot(PSTGMamba_acc, marker='o', label="PSTG-Mamba", linewidth=2.5, color='#d62728')
ax1.plot(PSTGMamba_AdvOnly_acc, marker='o', label="PSTG-Mamba (AdvOnly)", linewidth=1, color='#2ca02c')
ax1.plot(PSTGMamba_DiffOnly_acc, marker='o', label="PSTG-Mamba (DiffOnly)", linewidth=1, color='#ff7f0e')
ax1.plot(STGMamba_acc, marker='o', label="STG-Mamba", linewidth=1, color='#1f77b4')
ax1.axhline(y=0, linestyle='dashed', color='black', linewidth=0.8)
ax1.axhline(y=0.2, linestyle='dashed', color='black', linewidth=0.8)
ax1.axhline(y=0.5, linestyle='dashed', color='black', linewidth=0.8)
ax1.bar(np.arange(0, 24, 1), PSTGMamba_mean_acc, width=0.65, color='#7e7e7e', alpha=0.8)
ax1.set_xlim([-0.5, 23.5])
ax1.set_xticks(np.linspace(0, 23, 24))
ax1.set_xticklabels(np.linspace(1, 24, 24, dtype=int))
ax1.set_ylim([-0.05, 1.05])
ax1.set_yticks(np.linspace(0, 1.0, 11))
ax1.legend(ncol=1, frameon=False, loc='best')
ax1.set_xlabel("Forecast lead (months)")
ax1.set_ylabel("Correlation skill")

ax2 = plt.subplot(1, 2, 2)
ax2.set_title(r'$\bf{(b)}$', loc='left')
ax2.plot(PSTGMamba_rmse, marker='o', label="PSTG-Mamba", linewidth=2.5, color='#d62728')
ax2.plot(PSTGMamba_AdvOnly_rmse, marker='o', label="PSTG-Mamba (AdvOnly)", linewidth=1, color='#2ca02c')
ax2.plot(PSTGMamba_DiffOnly_rmse, marker='o', label="PSTG-Mamba (DiffOnly)", linewidth=1, color='#ff7f0e')
ax2.plot(STGMamba_rmse, marker='o', label="STG-Mamba", linewidth=1, color='#1f77b4')
ax2.axhline(y=0, linestyle='dashed', color='black', linewidth=0.8)
ax2.axhline(y=0.2, linestyle='dashed', color='black', linewidth=0.8)
ax2.bar(np.arange(0, 24, 1), PSTGMamba_mean_rmse, width=0.65, color='#7e7e7e', alpha=0.8)
ax2.set_xlim([-0.5, 23.5])
ax2.set_xticks(np.linspace(0, 23, 24))
ax2.set_xticklabels(np.linspace(1, 24, 24, dtype=int))
ax2.set_ylim([-0.05, 1.1])
ax2.set_yticks(np.linspace(0, 1.1, 12))
ax2.legend(ncol=1, frameon=False, loc='best')
ax2.set_xlabel("Forecast lead (months)")
ax2.set_ylabel("RMSE ($^\circ$C)")

plt.tight_layout()

plt.savefig('./se_physics-modulation_acc_rmse.pdf', dpi=500, bbox_inches='tight')
plt.show()