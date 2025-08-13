import numpy as np
from matplotlib import pyplot as plt
import matplotlib as mpl

percentage = np.load('ablation_study_PSTG-Mamba.npz')
percentage_kfu = percentage['percentage_kfu']
percentage_dfl = percentage['percentage_dfl']
percentage_gsssm = percentage['percentage_gsssm']
percentage_sts3m = percentage['percentage_sts3m']
error_bar_kfu = percentage['error_bar_kfu']
error_bar_dfl = percentage['error_bar_dfl']
error_bar_gsssm = percentage['error_bar_gsssm']
error_bar_sts3m = percentage['error_bar_sts3m']

xticks = np.arange(0, 5, 1)

plt.rcParams['font.family'] = 'Times New Roman'
mpl.rcParams['mathtext.fontset'] = 'custom'
mpl.rcParams['mathtext.rm'] = 'Times New Roman'
mpl.rcParams['mathtext.it'] = 'Times New Roman:italic'
mpl.rcParams['mathtext.bf'] = 'Times New Roman:bold'
plt.rcParams['font.size'] = '9'
fig = plt.figure(figsize=(10, 5), dpi=100)

ax1 = plt.subplot(2, 2, 1)
ax1.set_title(r'$\bf{(a)}$ w/o KF-Upgrading', loc='left')
ax1.axvline(x=0, linestyle='--', color='black', linewidth=1)
for i in range(0, 5, 1):
    if percentage_kfu[i] > 0:
        ax1.barh(i, percentage_kfu[i], height=0.5, color='#d62728', alpha=1, xerr=error_bar_kfu[0][i],
                 error_kw={'elinewidth': 1.5, 'ecolor': '0.2', 'capsize': 1.5})
    else:
        ax1.barh(i, percentage_kfu[i], height=0.5, color='#1f77b4', alpha=1, xerr=error_bar_kfu[1][i],
                 error_kw={'elinewidth': 1.5, 'ecolor': '0.2', 'capsize': 1.5})
ax1.set_xlim(-20, 20)
ax1.set_xticks(np.arange(-20, 21, 10))
ax1.set_xticklabels(['-20%', '-10%', '0%', '10%', '20%'])
ax1.set_yticks(np.arange(0, 5, 1))
ax1.set_yticklabels(['CS', 'RMSE', 'Inf. Time', 'Params', 'FLOPs'], rotation=45)

ax2 = plt.subplot(2, 2, 2)
ax2.set_title(r'$\bf{(b)}$ w/o Dynamic Filter Linear', loc='left')
ax2.axvline(x=0, linestyle='--', color='black', linewidth=1)
for i in range(0, 5, 1):
    if percentage_dfl[i] > 0:
        ax2.barh(i, percentage_dfl[i], height=0.5, color='#d62728', alpha=1, xerr=error_bar_dfl[0][i],
                 error_kw={'elinewidth': 1.5, 'ecolor': '0.2', 'capsize': 1.5})
    else:
        ax2.barh(i, percentage_dfl[i], height=0.5, color='#1f77b4', alpha=1, xerr=error_bar_dfl[1][i],
                 error_kw={'elinewidth': 1.5, 'ecolor': '0.2', 'capsize': 1.5})
ax2.set_xlim(-20, 20)
ax2.set_xticks(np.arange(-20, 21, 10))
ax2.set_xticklabels(['-20%', '-10%', '0%', '10%', '20%'])
ax2.set_yticks(np.arange(0, 5, 1))
ax2.set_yticklabels(['CS', 'RMSE', 'Inf. Time', 'Params', 'FLOPs'], rotation=45)

ax3 = plt.subplot(2, 2, 3)
ax3.set_title(r'$\bf{(c)}$ w/o GSSSM', loc='left')
ax3.axvline(x=0, linestyle='--', color='black', linewidth=1)
for i in range(0, 5, 1):
    if percentage_gsssm[i] > 0:
        ax3.barh(i, percentage_gsssm[i], height=0.5, color='#d62728', alpha=1, xerr=error_bar_gsssm[0][i],
                 error_kw={'elinewidth': 1.5, 'ecolor': '0.2', 'capsize': 1.5})
    else:
        ax3.barh(i, percentage_gsssm[i], height=0.5, color='#1f77b4', alpha=1, xerr=error_bar_gsssm[1][i],
                 error_kw={'elinewidth': 1.5, 'ecolor': '0.2', 'capsize': 1.5})
ax3.set_xlim(-20, 20)
ax3.set_xticks(np.arange(-20, 21, 10))
ax3.set_xticklabels(['-20%', '-10%', '0%', '10%', '20%'])
ax3.set_yticks(np.arange(0, 5, 1))
ax3.set_yticklabels(['CS', 'RMSE', 'Inf. Time', 'Params', 'FLOPs'], rotation=45)

ax4 = plt.subplot(2, 2, 4)
ax4.set_title(r'$\bf{(d)}$ w/o ST-S3M', loc='left')
ax4.axvline(x=0, linestyle='--', color='black', linewidth=1)
for i in range(0, 5, 1):
    if percentage_sts3m[i] > 0:
        ax4.barh(i, percentage_sts3m[i], height=0.5, color='#d62728', alpha=1, xerr=error_bar_sts3m[0][i],
                 error_kw={'elinewidth': 1.5, 'ecolor': '0.2', 'capsize': 1.5})
    else:
        ax4.barh(i, percentage_sts3m[i], height=0.5, color='#1f77b4', alpha=1, xerr=error_bar_sts3m[1][i],
                 error_kw={'elinewidth': 1.5, 'ecolor': '0.2', 'capsize': 1.5})
ax4.set_xlim(-20, 20)
ax4.set_xticks(np.arange(-20, 21, 10))
ax4.set_xticklabels(['-20%', '-10%', '0%', '10%', '20%'])
ax4.set_yticks(np.arange(0, 5, 1))
ax4.set_yticklabels(['CS', 'RMSE', 'Inf. Time', 'Params', 'FLOPs'], rotation=45)

plt.tight_layout()

plt.savefig('./ablation_study_PSTG-Mamba.pdf', dpi=500, bbox_inches='tight')
plt.show()