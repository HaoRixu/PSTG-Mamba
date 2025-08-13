import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
from sklearn.metrics import explained_variance_score
from scipy import stats
from netCDF4 import Dataset
from scipy.stats import gaussian_kde
import matplotlib.ticker as ticker

def cal_metric(y_obs, y_pred):
    CR = r2_score(y_obs, y_pred)
    RMSE = np.sqrt(mean_squared_error(y_obs,y_pred))
    EV = explained_variance_score(y_obs, y_pred)

    stats.normaltest(y_obs)
    tval = ((110 - np.mean(y_obs)) / stats.sem(y_obs))
    td = stats.t(len(y_obs) - 1)
    p_obs = 2 * td.sf(tval)

    stats.normaltest(y_pred)
    tval = ((110 - np.mean(y_pred)) / stats.sem(y_pred))
    td = stats.t(len(y_pred) - 1)
    p_pred = 2 * td.sf(tval)
    return EV, p_obs, p_pred, CR, RMSE

data = np.load('se_physics-modulation_density_plot.npz')
PSTGMamba = data['PSTGMamba']
PSTGMamba_a = data['PSTGMamba_AdvOnly']
PSTGMamba_d = data['PSTGMamba_DiffOnly']
STGMamba = data['STGMamba']
obs = data['obs']

# PSTGMamba
obs_PSTGMamba = np.vstack([obs, PSTGMamba])
obs_PSTGMamba_z = gaussian_kde(obs_PSTGMamba)(obs_PSTGMamba)
PSTGMamba_idx = obs_PSTGMamba_z.argsort()
PSTGMamba_x, PSTGMamba_y, PSTGMamba_z = obs[PSTGMamba_idx], PSTGMamba[PSTGMamba_idx], obs_PSTGMamba_z[PSTGMamba_idx]

# PSTGMamba_DiffOnly
obs_PSTGMamba_d = np.vstack([obs, PSTGMamba_d])
obs_PSTGMamba_d_z = gaussian_kde(obs_PSTGMamba_d)(obs_PSTGMamba_d)
PSTGMamba_d_idx = obs_PSTGMamba_d_z.argsort()
PSTGMamba_d_x, PSTGMamba_d_y, PSTGMamba_d_z = obs[PSTGMamba_d_idx], PSTGMamba_d[PSTGMamba_d_idx], obs_PSTGMamba_d_z[PSTGMamba_d_idx]

# PSTGMamba_AdvOnly
obs_PSTGMamba_a = np.vstack([obs, PSTGMamba_a])
obs_PSTGMamba_a_z = gaussian_kde(obs_PSTGMamba_a)(obs_PSTGMamba_a)
PSTGMamba_a_idx = obs_PSTGMamba_a_z.argsort()
PSTGMamba_a_x, PSTGMamba_a_y, PSTGMamba_a_z = obs[PSTGMamba_a_idx], PSTGMamba_a[PSTGMamba_a_idx], obs_PSTGMamba_a_z[PSTGMamba_a_idx]

# STGMamba
obs_STGMamba = np.vstack([obs, STGMamba])
obs_STGMamba_z = gaussian_kde(obs_STGMamba)(obs_STGMamba)
STGMamba_idx = obs_STGMamba_z.argsort()
STGMamba_x, STGMamba_y, STGMamba_z = obs[STGMamba_idx], STGMamba[STGMamba_idx], obs_STGMamba_z[STGMamba_idx]

vmax = max(np.max(PSTGMamba_z), np.max(PSTGMamba_d_z), np.max(PSTGMamba_a_z), np.max(STGMamba_z))
vmin = min(np.min(PSTGMamba_z), np.min(PSTGMamba_d_z), np.min(PSTGMamba_a_z), np.min(STGMamba_z))
print('all models:', vmin, vmax)
v_min = 0
v_max = 4.5

plt.rcParams['font.family'] = 'Times New Roman'
mpl.rcParams['mathtext.fontset'] = 'custom'
mpl.rcParams['mathtext.rm'] = 'Times New Roman'
mpl.rcParams['mathtext.it'] = 'Times New Roman:italic'
mpl.rcParams['mathtext.bf'] = 'Times New Roman:bold'
plt.rcParams['font.size'] = '9'

fig = plt.figure(figsize=(10, 3.5))

ax3 = plt.subplot(1, 4, 1)
ax3.set_title(r'$\bf{(c)}$' + ' PSTG-Mamba', loc='left')
a3 = ax3.scatter(PSTGMamba_x, PSTGMamba_y, c=PSTGMamba_z, s=10, cmap='jet', label='LST', vmin=v_min, vmax=v_max)
ax3.set_ylabel('Forecast')
ax3.set_xlabel('Observation')
ax3.set_xlim(23, 30)
ax3.set_ylim(23, 30)
ax3.set_xticks(np.arange(23, 31, 1))
ax3.set_xticklabels(np.arange(-2, 2, 0.5))
ax3.set_yticks(np.arange(23, 31, 1))
ax3.set_yticklabels(np.arange(-2, 2, 0.5))
ax3.plot([23, 30], [23, 30], '-', lw=1, color="#858585")
ax3.text(23.4, 29.2, r'Explained Variation = 99.39%', fontsize=7)
ax3.text(23.4, 28.6, r'P(Observation) < 0.001', fontsize=7)
ax3.text(23.4, 28.0, r'P(Prediction) < 0.001', fontsize=7)
ax3.text(23.4, 27.4, r'RMSE = 0.0834$^\circ$C', fontsize=7)
ax3.text(23.4, 26.8, r'CS = 0.9942', fontsize=7)

ax4 = plt.subplot(1, 4, 2)
ax4.set_title(r'$\bf{(d)}$' + ' PSTG-Mamba (AdvOnly)', loc='left')
a4 = ax4.scatter(PSTGMamba_a_x, PSTGMamba_a_y, c=PSTGMamba_a_z, s=10, cmap='jet', label='LST', vmin=v_min, vmax=v_max)
ax4.set_ylabel('Forecast')
ax4.set_xlabel('Observation')
ax4.set_xlim(23, 30)
ax4.set_ylim(23, 30)
ax4.set_xticks(np.arange(23, 31, 1))
ax4.set_xticklabels(np.arange(-2, 2, 0.5))
ax4.set_yticks(np.arange(23, 31, 1))
ax4.set_yticklabels(np.arange(-2, 2, 0.5))
ax4.plot([23, 30], [23, 30], '-', lw=1, color="#858585")
ax4.text(23.4, 29.2, r'Explained Variation = 98.84%', fontsize=7)
ax4.text(23.4, 28.6, r'P(Observation) < 0.001', fontsize=7)
ax4.text(23.4, 28.0, r'P(Prediction) < 0.001', fontsize=7)
ax4.text(23.4, 27.4, r'RMSE = 0.1289$^\circ$C', fontsize=7)
ax4.text(23.4, 26.8, r'CS = 0.9877', fontsize=7)

ax5 = plt.subplot(1, 4, 3)
ax5.set_title(r'$\bf{(e)}$' + ' PSTG-Mamba (DiffOnly)', loc='left')
a5 = ax5.scatter(PSTGMamba_d_x, PSTGMamba_d_y, c=PSTGMamba_d_z, s=10, cmap='jet', label='LST', vmin=v_min, vmax=v_max)
ax5.set_ylabel('Forecast')
ax5.set_xlabel('Observation')
ax5.set_xlim(23, 30)
ax5.set_ylim(23, 30)
ax5.set_xticks(np.arange(23, 31, 1))
ax5.set_xticklabels(np.arange(-2, 2, 0.5))
ax5.set_yticks(np.arange(23, 31, 1))
ax5.set_yticklabels(np.arange(-2, 2, 0.5))
ax5.plot([23, 30], [23, 30], '-', lw=1, color="#858585")
ax5.text(23.4, 29.2, r'Explained Variation = 98.76%', fontsize=7)
ax5.text(23.4, 28.6, r'P(Observation) < 0.001', fontsize=7)
ax5.text(23.4, 28.0, r'P(Prediction) < 0.001', fontsize=7)
ax5.text(23.4, 27.4, r'RMSE = 0.1381$^\circ$C', fontsize=7)
ax5.text(23.4, 26.8, r'CS = 0.98355', fontsize=7)

ax6 = plt.subplot(1, 4, 4)
ax6.set_title(r'$\bf{(f)}$' + ' STG-Mamba', loc='left')
a6 = ax6.scatter(STGMamba_x, STGMamba_y, c=STGMamba_z, s=10, cmap='jet', label='LST', vmin=v_min, vmax=v_max)
ax6.set_ylabel('Forecast')
ax6.set_xlabel('Observation')
ax6.set_xlim(23, 30)
ax6.set_ylim(23, 30)
ax6.set_xticks(np.arange(23, 31, 1))
ax6.set_xticklabels(np.arange(-2, 2, 0.5))
ax6.set_yticks(np.arange(23, 31, 1))
ax6.set_yticklabels(np.arange(-2, 2, 0.5))
ax6.plot([23, 30], [23, 30], '-', lw=1, color="#858585")
ax6.text(23.4, 29.2, r'Explained Variation = 97.46%', fontsize=7)
ax6.text(23.4, 28.6, r'P(Observation) < 0.001', fontsize=7)
ax6.text(23.4, 28.0, r'P(Prediction) < 0.001', fontsize=7)
ax6.text(23.4, 27.4, r'RMSE = 0.2198$^\circ$C', fontsize=7)
ax6.text(23.4, 26.8, r'CS = 0.9582', fontsize=7)

plt.tight_layout()
plt.subplots_adjust(wspace=0.3, hspace=0.3)
cb = fig.colorbar(a3, ax=[ax3, ax4, ax5, ax6],
                  orientation='horizontal', pad=0.18, shrink=0.5, aspect=40)
tick_locator = ticker.MaxNLocator(nbins=10)
cb.locator = tick_locator
cb.set_ticks(ticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5])
cb.set_ticklabels(['0%', '5%', '10%', '15%', '20%', '25%', '30%', '35%', '40%', '45%'])
cb.update_ticks()

plt.savefig('./se_physics-modulation_density_plot.pdf', dpi=500, bbox_inches='tight')
plt.show()