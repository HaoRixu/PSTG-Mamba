import numpy as np
from matplotlib import pyplot as plt
import matplotlib as mpl

metric = np.load('se_input_variables.npz')
PSTGMamba_acc = metric['PSTGMamba_acc']
PSTGMamba_rmse = metric['PSTGMamba_rmse']
wo_HC_acc = metric['wo_HC_acc']
wo_HC_rmse = metric['wo_HC_rmse']
wo_UV_acc = metric['wo_UV_acc']
wo_UV_rmse = metric['wo_UV_rmse']
wo_U_acc = metric['wo_U_acc']
wo_U_rmse = metric['wo_U_rmse']
wo_V_acc = metric['wo_V_acc']
wo_V_rmse = metric['wo_V_rmse']

plt.rcParams['font.family'] = 'Times New Roman'
mpl.rcParams['mathtext.fontset'] = 'custom'
mpl.rcParams['mathtext.rm'] = 'Times New Roman'
mpl.rcParams['mathtext.it'] = 'Times New Roman:italic'
mpl.rcParams['mathtext.bf'] = 'Times New Roman:bold'
plt.rcParams['font.size'] = '9'

fig = plt.figure(figsize=(10, 3))  # 10, 3
ax1 = fig.add_subplot(1, 2, 1)
ax1.set_title(r'$\bf{(a)}$', loc='left')
ax1.plot(PSTGMamba_acc, marker='o', label="PSTG-Mamba", linewidth=2.5, color='#d62728')
ax1.plot(wo_HC_acc, marker='o', label="w/o HC", linewidth=1, color='#2ca02c')
ax1.plot(wo_UV_acc, marker='o', label="w/o U/V-Wind", linewidth=1, color='#ff7f0e')
ax1.plot(wo_U_acc, marker='o', label="w/o U-Wind", linewidth=1, color='#1f77b4')
ax1.plot(wo_V_acc, marker='o', label="w/o V-Wind", linewidth=1, color='#17becf')
ax1.axhline(y=0.5, linestyle='dashed', color='black', linewidth=0.8)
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
ax2.plot(wo_HC_rmse, marker='o', label="w/o HC", linewidth=1, color='#2ca02c')
ax2.plot(wo_UV_rmse, marker='o', label="w/o U/V-Wind", linewidth=1, color='#ff7f0e')
ax2.plot(wo_U_rmse, marker='o', label="w/o U-Wind", linewidth=1, color='#1f77b4')
ax2.plot(wo_V_rmse, marker='o', label="w/o V-Wind", linewidth=1, color='#17becf')
ax2.set_xlim([-0.5, 23.5])
ax2.set_xticks(np.linspace(0, 23, 24))
ax2.set_xticklabels(np.linspace(1, 24, 24, dtype=int))
ax2.set_ylim([-0.05, 1.1])
ax2.set_yticks(np.linspace(0, 1.1, 12))
ax2.legend(ncol=1, frameon=False, loc='best')
ax2.set_xlabel("Forecast lead (months)")
ax2.set_ylabel("RMSE ($^\circ$C)")

plt.tight_layout()

plt.savefig('./se_input_variables.pdf', dpi=500, bbox_inches='tight')
plt.show()