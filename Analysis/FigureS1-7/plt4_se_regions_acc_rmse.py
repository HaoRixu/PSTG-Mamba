import numpy as np
from matplotlib import pyplot as plt
import matplotlib as mpl

region_metric = np.load('se_regions_acc_rmse.npz')
PIA_acc = region_metric['PSTGMamba_PIA_acc']
PIA_rmse = region_metric['PSTGMamba_PIA_rmse']
PI_acc = region_metric['PSTGMamba_PI_acc']
PI_rmse = region_metric['PSTGMamba_PI_rmse']
PA_acc = region_metric['PSTGMamba_PA_acc']
PA_rmse = region_metric['PSTGMamba_PA_rmse']
IA_acc = region_metric['PSTGMamba_IA_acc']
IA_rmse = region_metric['PSTGMamba_IA_rmse']
P_acc = region_metric['PSTGMamba_P_acc']
P_rmse = region_metric['PSTGMamba_P_rmse']

TN_acc = region_metric['PSTGMamba_TN_acc']
TN_rmse = region_metric['PSTGMamba_TN_rmse']
TS_acc = region_metric['PSTGMamba_TS_acc']
TS_rmse = region_metric['PSTGMamba_TS_rmse']
T_acc = region_metric['PSTGMamba_T_acc']
T_rmse = region_metric['PSTGMamba_T_rmse']
NS_acc = region_metric['PSTGMamba_NS_acc']
NS_rmse = region_metric['PSTGMamba_NS_rmse']

plt.rcParams['font.family'] = 'Times New Roman'
mpl.rcParams['mathtext.fontset'] = 'custom'
mpl.rcParams['mathtext.rm'] = 'Times New Roman'
mpl.rcParams['mathtext.it'] = 'Times New Roman:italic'
mpl.rcParams['mathtext.bf'] = 'Times New Roman:bold'
plt.rcParams['font.size'] = '9'

fig = plt.figure(figsize=(10, 5))
ax1 = fig.add_subplot(2, 2, 1)
ax1.set_title(r'$\bf{(a)}$', loc='left')
ax1.plot(PIA_acc, marker='o', label="PO+IO+AO", linewidth=2.5, color='#d62728')
ax1.plot(PI_acc, marker='o', label="PO+IO", linewidth=1, color='#2ca02c')
ax1.plot(PA_acc, marker='o', label="PO+AO", linewidth=1, color='#ff7f0e')
ax1.plot(IA_acc, marker='o', label="IO+AO", linewidth=1, color='#1f77b4')
ax1.plot(P_acc, marker='o', label="PO", linewidth=1, color='#17becf')
ax1.axhline(y=0.5, linestyle='dashed', color='black', linewidth=0.8)
ax1.set_xlim([-0.5, 23.5])
ax1.set_xticks(np.linspace(0, 23, 24))
ax1.set_xticklabels(np.linspace(1, 24, 24, dtype=int))
ax1.set_ylim([-0.05, 1.05])
ax1.set_yticks(np.linspace(0, 1.0, 11))
ax1.legend(ncol=1, frameon=False, loc='best')
ax1.set_xlabel("Forecast lead (months)")
ax1.set_ylabel("Correlation skill")

ax2 = plt.subplot(2, 2, 2)
ax2.set_title(r'$\bf{(b)}$', loc='left')
ax2.plot(PIA_rmse, marker='o', label="PO+IO+AO", linewidth=2.5, color='#d62728')
ax2.plot(PI_rmse, marker='o', label="PO+IO", linewidth=1, color='#2ca02c')
ax2.plot(PA_rmse, marker='o', label="PO+AO", linewidth=1, color='#ff7f0e')
ax2.plot(IA_rmse, marker='o', label="IO+AO", linewidth=1, color='#1f77b4')
ax2.plot(P_rmse, marker='o', label="PO", linewidth=1, color='#17becf')
ax2.set_xlim([-0.5, 23.5])
ax2.set_xticks(np.linspace(0, 23, 24))
ax2.set_xticklabels(np.linspace(1, 24, 24, dtype=int))
ax2.set_ylim([0.05, 1.2])
ax2.set_yticks(np.linspace(0.1, 1.2, 12))
ax2.legend(ncol=1, frameon=False, loc='best')
ax2.set_xlabel("Forecast lead (months)")
ax2.set_ylabel("RMSE ($^\circ$C)")

ax3 = fig.add_subplot(2, 2, 3)
ax3.set_title(r'$\bf{(c)}$', loc='left')
ax3.plot(PIA_acc, marker='o', label="Tropical+NH+SH", linewidth=2.5, color='#d62728')
ax3.plot(TN_acc, marker='o', label="Tropical+NH", linewidth=1, color='#2ca02c')
ax3.plot(TS_acc, marker='o', label="Tropical+SH", linewidth=1, color='#ff7f0e')
ax3.plot(NS_acc, marker='o', label="NH+SH", linewidth=1, color='#1f77b4')
ax3.plot(T_acc, marker='o', label="Tropical", linewidth=1, color='#17becf')
ax3.axhline(y=0.5, linestyle='dashed', color='black', linewidth=0.8)
ax3.set_xlim([-0.5, 23.5])
ax3.set_xticks(np.linspace(0, 23, 24))
ax3.set_xticklabels(np.linspace(1, 24, 24, dtype=int))
ax3.set_ylim([-0.05, 1.05])
ax3.set_yticks(np.linspace(0, 1.0, 11))
ax3.legend(ncol=1, frameon=False, loc='best')
ax3.set_xlabel("Forecast lead (months)")
ax3.set_ylabel("Correlation skill")

ax4 = plt.subplot(2, 2, 4)
ax4.set_title(r'$\bf{(d)}$', loc='left')
ax4.plot(PIA_rmse, marker='o', label="Tropical+NH+SH", linewidth=2.5, color='#d62728')
ax4.plot(TN_rmse, marker='o', label="Tropical+NH", linewidth=1, color='#2ca02c')
ax4.plot(TS_rmse, marker='o', label="Tropical+SH", linewidth=1, color='#ff7f0e')
ax4.plot(NS_rmse, marker='o', label="NH+SH", linewidth=1, color='#1f77b4')
ax4.plot(T_rmse, marker='o', label="Tropical", linewidth=1, color='#17becf')
ax4.set_xlim([-0.5, 23.5])
ax4.set_xticks(np.linspace(0, 23, 24))
ax4.set_xticklabels(np.linspace(1, 24, 24, dtype=int))
ax4.set_ylim([0.05, 1.2])
ax4.set_yticks(np.linspace(0.1, 1.2, 12))
ax4.legend(ncol=1, frameon=False, loc='best')
ax4.set_xlabel("Forecast lead (months)")
ax4.set_ylabel("RMSE ($^\circ$C)")

plt.tight_layout()
plt.subplots_adjust(hspace=0.3, wspace=0.15)

plt.savefig('./se_regions_acc_rmse.pdf', dpi=500, bbox_inches='tight')
plt.show()
