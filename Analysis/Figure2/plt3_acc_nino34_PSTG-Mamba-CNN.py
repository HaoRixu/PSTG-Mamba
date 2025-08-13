import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import matplotlib.ticker as ticker
import matplotlib as mpl

cs_index = np.load('acc_nino34_PSTG-Mamba-CNN.npz')
PSTGMamba_index = cs_index['PSTGMamba_index']
CNN_index = cs_index['CNN_index']

columns = np.arange(1, 24, 1)
index = ['DJF', 'NDJ', 'OND', 'SON', 'ASO', 'JAS', 'JJA', 'MJJ', 'AMJ', 'MAM', 'FMA', 'JFM']
CNN_index = pd.DataFrame(CNN_index, columns=columns, index=index)
PSTGMamba_index = pd.DataFrame(PSTGMamba_index, columns=columns, index=index)

plt.rcParams['font.family'] = 'Times New Roman'
mpl.rcParams['mathtext.fontset'] = 'custom'
mpl.rcParams['mathtext.rm'] = 'Times New Roman'
mpl.rcParams['mathtext.it'] = 'Times New Roman:italic'
mpl.rcParams['mathtext.bf'] = 'Times New Roman:bold'
plt.rcParams['font.size'] = '9'
fig = plt.figure(figsize=(10, 4))
ax1 = fig.add_subplot(1, 2, 1)
ax1.set_title(r'$\bf{(c)}$', loc='left')
a1 = ax1.imshow(PSTGMamba_index, cmap='Reds', vmin=0, vmax=1)
for i in range(PSTGMamba_index.shape[0]):
    for j in range(PSTGMamba_index.shape[1]):
        if PSTGMamba_index.values[i, j] > 0.5:
            ax1.add_patch(plt.Rectangle((j-0.5, i-0.5), 1, 1, hatch='///', linewidth=0, color='black', fill=False))
ax1.set_xlabel("Forecast lead (months)")
ax1.set_ylabel("Target season")
ax1.set_xticks(np.arange(0, 23, 1))
ax1.set_xticklabels(np.arange(1, 24, 1))
ax1.set_yticks(np.arange(0, 12, 1))
ax1.set_yticklabels(['DJF', 'NDJ', 'OND', 'SON', 'ASO', 'JAS', 'JJA', 'MJJ', 'AMJ', 'MAM', 'FMA', 'JFM'])

ax2 = fig.add_subplot(1, 2, 2)
ax2.set_title(r'$\bf{(d)}$', loc='left')
a2 = ax2.imshow(CNN_index, cmap='Reds', vmin=0, vmax=1)
for i in range(CNN_index.shape[0]):
    for j in range(CNN_index.shape[1]):
        if CNN_index.values[i, j] > 0.5:
            ax2.add_patch(plt.Rectangle((j-0.5, i-0.5), 1, 1, hatch='///', linewidth=0, color='black', fill=False))
ax2.set_xlabel("Forecast lead (months)")
ax2.set_xticks(np.arange(0, 23, 1))
ax2.set_xticklabels(np.arange(1, 24, 1))
ax2.set_yticks(np.arange(0, 12, 1))
ax2.set_yticklabels(['DJF', 'NDJ', 'OND', 'SON', 'ASO', 'JAS', 'JJA', 'MJJ', 'AMJ', 'MAM', 'FMA', 'JFM'])

plt.tight_layout()
plt.subplots_adjust(left=None, bottom=None, right=None, top=None, wspace=0.15, hspace=0.1)
cb = fig.colorbar(a1, ax=[ax1, ax2], label='Correlation skill', orientation='horizontal', shrink=0.5, aspect=30, pad=0.15)
tick_locator = ticker.MaxNLocator(nbins=11)  # colorbar上的刻度值个数
cb.locator = tick_locator
cb.set_ticks(np.linspace(0, 1, 11))
cb.update_ticks()
# plt.savefig('./acc_nino34_PSTG-Mamba-CNN.pdf', dpi=500, bbox_inches='tight')
plt.show()