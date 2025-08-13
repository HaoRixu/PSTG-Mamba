import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl

acc_PSTGMamba_index = np.load('acc_nino34_PSTG-Mamba.npz')
PSTGMamba_index = acc_PSTGMamba_index['PSTGMamba_index']
PSTGMamba_index_error1 = acc_PSTGMamba_index['PSTGMamba_index_error1']
PSTGMamba_index_error2 = acc_PSTGMamba_index['PSTGMamba_index_error2']

acc_baselines_index = np.load('acc_nino34_Baselines.npz')
CNN_index = acc_baselines_index['CNN_index']
ConvLSTM_index = acc_baselines_index['ConvLSTM_index']
Geoformer_index = acc_baselines_index['Geoformer_index']
PhyDNet_index = acc_baselines_index['PhyDNet_index']
PredRNN_index = acc_baselines_index['PredRNN_index']
ECMWF_index = acc_baselines_index['ECMWF_index']
JMA_index = acc_baselines_index['JMA_index']
KMA_SNU_index = acc_baselines_index['KMA_SNU_index']
MetFRANCE_index = acc_baselines_index['MetFRANCE_index']
NASA_GMAO_index = acc_baselines_index['NASA_GMAO_index']
dyn_ave = acc_baselines_index['dyn_ave']
CPC_CA_index = acc_baselines_index['CPC_CA_index']
UCLA_TCD_index = acc_baselines_index['UCLA_TCD_index']
stat_ave = acc_baselines_index['stat_ave']

plt.figure()
plt.rcParams['font.family'] = 'Times New Roman'
mpl.rcParams['mathtext.fontset'] = 'custom'
mpl.rcParams['mathtext.rm'] = 'Times New Roman'
mpl.rcParams['mathtext.it'] = 'Times New Roman:italic'
mpl.rcParams['mathtext.bf'] = 'Times New Roman:bold'
plt.rcParams['font.size'] = '9'
fig1, ax = plt.subplots(1, 1, figsize=(10, 3.5))
plt.title(r'$\bf{(a)}$', loc='left')
plt.plot(PSTGMamba_index, marker='o', label="PSTG-Mamba", linewidth=2.5, color='#d62728')
plt.fill_between(np.arange(0, 24, 1), PSTGMamba_index_error1, PSTGMamba_index_error2, alpha=0.3, color='#d62728')
plt.plot(CNN_index, marker='D', label="CNN", color='#2ca02c')
plt.plot(ConvLSTM_index, marker='D', label="ConvLSTM", color='#ff7f0e')
plt.plot(Geoformer_index, marker='D', label="3D-Geoformer", color='#1f77b4')
plt.plot(PhyDNet_index, marker='D', label="PhyDNet", color='#17becf')
plt.plot(PredRNN_index, marker='D', label="PredRNN", color='#bcbd22')
plt.plot(ECMWF_index, marker='>', label="ECMWF", color='#7f7f7f')
plt.plot(JMA_index, marker='>', label="JMA", color='#e377c2')
plt.plot(KMA_SNU_index, marker='>', label="KMA SNU", color='#8c564b')
plt.plot(MetFRANCE_index, marker='>', label="MetFRANCE", color='#9467bd')
plt.plot(NASA_GMAO_index, marker='>', label="NASA GMAO", color='#d62728')
plt.plot(CPC_CA_index, marker='<', label="CPC CA", color='#2ca02c')
plt.plot(UCLA_TCD_index, marker='<', label="UCLA-TCD", color='#ff7f0e')
plt.plot(dyn_ave, label="DYN AVE", linestyle='--', color='#1f77b4')
plt.plot(stat_ave, label="STAT AVE", linestyle='--', color='#17becf')

plt.axhline(y=0.5, linestyle='dashed', color='black', linewidth=0.8)
plt.xlim([-0.5, 23.5])
ax.set_xticks(np.linspace(0, 23, 24))
ax.set_xticklabels(np.linspace(1, 24, 24, dtype=int))
plt.ylim([0.1, 1.1])
ax.set_yticks(np.linspace(0.1, 1.0, 10))
plt.legend(ncol=3, frameon=False, loc='best')
plt.xlabel("Forecast lead (months)")
plt.ylabel("Correlation skill")

plt.tight_layout()
# plt.savefig('./acc_nino34_PSTG-Mamba.pdf', dpi=500, bbox_inches='tight')
plt.show()