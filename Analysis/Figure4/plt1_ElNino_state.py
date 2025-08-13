import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap
import matplotlib.patches as patches
import matplotlib.ticker as ticker
import matplotlib.colors as colors
import math
import matplotlib as mpl

ElNino_state = np.load('ElNino_state.npz')
thetao_3 = ElNino_state['thetao_3']
thetao_6 = ElNino_state['thetao_6']
thetao_9 = ElNino_state['thetao_9']
thetao_12 = ElNino_state['thetao_12']
thetao_15 = ElNino_state['thetao_15']
thetao_18 = ElNino_state['thetao_18']
sig_matrix_3 = ElNino_state['sig_matrix_3']
sig_matrix_6 = ElNino_state['sig_matrix_6']
sig_matrix_9 = ElNino_state['sig_matrix_9']
sig_matrix_12 = ElNino_state['sig_matrix_12']
sig_matrix_15 = ElNino_state['sig_matrix_15']
sig_matrix_18 = ElNino_state['sig_matrix_18']
longitude = ElNino_state['longitude']
latitude = ElNino_state['latitude']
fill_value = ElNino_state['fill_value'].item()

thetao_3 = np.where(thetao_3 == fill_value, np.nan, thetao_3)
thetao_6 = np.where(thetao_6 == fill_value, np.nan, thetao_6)
thetao_9 = np.where(thetao_9 == fill_value, np.nan, thetao_9)
thetao_12 = np.where(thetao_12 == fill_value, np.nan, thetao_12)
thetao_15 = np.where(thetao_15 == fill_value, np.nan, thetao_15)
thetao_18 = np.where(thetao_18 == fill_value, np.nan, thetao_18)

thetao_min = min(np.nanmin(thetao_3), np.nanmin(thetao_6), np.nanmin(thetao_9),
                 np.nanmin(thetao_12), np.nanmin(thetao_15), np.nanmin(thetao_18)
                 )
thetao_max = max(np.nanmax(thetao_3), np.nanmax(thetao_6), np.nanmax(thetao_9),
                 np.nanmax(thetao_12), np.nanmax(thetao_15), np.nanmax(thetao_18)
                 )
print('thetao')
print(thetao_min, thetao_max)
print(math.floor(thetao_min), math.ceil(thetao_max))
thetao_norm = colors.Normalize(vmin=math.floor(thetao_min), vmax=math.ceil(thetao_max))

LON, LAT = np.meshgrid(longitude, latitude)

plt.rcParams['font.family'] = 'Times New Roman'   # 设置字体样式 Times New Roman, Helvetica
mpl.rcParams['mathtext.fontset'] = 'custom'
mpl.rcParams['mathtext.rm'] = 'Times New Roman'
mpl.rcParams['mathtext.it'] = 'Times New Roman:italic'
mpl.rcParams['mathtext.bf'] = 'Times New Roman:bold'
plt.rcParams['font.size'] = '6'
levels = np.linspace(math.floor(thetao_min), math.ceil(thetao_max), 100)
extend = 'neither'
cmap = 'turbo'

fig = plt.figure(figsize=(12, 3), dpi=500)

ax1 = plt.subplot(2, 3, 1)
ax1.set_title(r'$\bf{(a)}$'+' SSTA, Lead=3 month (SON) ', loc='left')
m1 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m1.fillcontinents(color='0.9')
m1.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m1(LON, LAT)
a1 = m1.contourf(LON, LAT, thetao_3, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax1.set_yticks(np.arange(-60, 61, 30))
ax1.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax1.set_xticks(np.arange(0, 361, 60))
ax1.set_xticklabels(['0$^{\circ}$', '60$^{\circ}$E', '120$^{\circ}$E', '180$^{\circ}$', '120$^{\circ}$W', '60$^{\circ}$W', '0$^{\circ}$'])
ax1.scatter(sig_matrix_3[:, 0], sig_matrix_3[:, 1], marker=',', color='black', s=0.03)

ax2 = plt.subplot(2, 3, 2)
ax2.set_title(r'$\bf{(b)}$'+' SSTA, Lead=6 month (JJA) ', loc='left')
m2 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m2.fillcontinents(color='0.9')
m2.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m2(LON, LAT)
a2 = m2.contourf(LON, LAT, thetao_6, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax2.set_yticks(np.arange(-60, 61, 30))
ax2.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax2.set_xticks(np.arange(0, 361, 60))
ax2.set_xticklabels(['0$^{\circ}$', '60$^{\circ}$E', '120$^{\circ}$E', '180$^{\circ}$', '120$^{\circ}$W', '60$^{\circ}$W', '0$^{\circ}$'])
ax2.scatter(sig_matrix_6[:, 0], sig_matrix_6[:, 1], marker=',', color='black', s=0.03)

ax3 = plt.subplot(2, 3, 3)
ax3.set_title(r'$\bf{(c)}$'+' SSTA, Lead=9 month (MAM) ', loc='left')
m3 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m3.fillcontinents(color='0.9')
m3.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m3(LON, LAT)
a3 = m3.contourf(LON, LAT, thetao_9, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax3.set_yticks(np.arange(-60, 61, 30))
ax3.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax3.set_xticks(np.arange(0, 361, 60))
ax3.set_xticklabels(['0$^{\circ}$', '60$^{\circ}$E', '120$^{\circ}$E', '180$^{\circ}$', '120$^{\circ}$W', '60$^{\circ}$W', '0$^{\circ}$'])
ax3.scatter(sig_matrix_9[:, 0], sig_matrix_9[:, 1], marker=',', color='black', s=0.03)

ax4 = plt.subplot(2, 3, 4)
ax4.set_title(r'$\bf{(d)}$'+' SSTA, Lead=12 month (DJF) ', loc='left')
m4 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m4.fillcontinents(color='0.9')
m4.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m4(LON, LAT)
a4 = m4.contourf(LON, LAT, thetao_12, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax4.set_yticks(np.arange(-60, 61, 30))
ax4.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax4.set_xticks(np.arange(0, 361, 60))
ax4.set_xticklabels(['0$^{\circ}$', '60$^{\circ}$E', '120$^{\circ}$E', '180$^{\circ}$', '120$^{\circ}$W', '60$^{\circ}$W', '0$^{\circ}$'])
ax4.scatter(sig_matrix_12[:, 0], sig_matrix_12[:, 1], marker=',', color='black', s=0.03)

ax5 = plt.subplot(2, 3, 5)
ax5.set_title(r'$\bf{(e)}$'+' SSTA, Lead=15 month (SON) ', loc='left')
m5 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m5.fillcontinents(color='0.9')
m5.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m5(LON, LAT)
a5 = m5.contourf(LON, LAT, thetao_15, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax5.set_yticks(np.arange(-60, 61, 30))
ax5.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax5.set_xticks(np.arange(0, 361, 60))
ax5.set_xticklabels(['0$^{\circ}$', '60$^{\circ}$E', '120$^{\circ}$E', '180$^{\circ}$', '120$^{\circ}$W', '60$^{\circ}$W', '0$^{\circ}$'])
ax5.scatter(sig_matrix_15[:, 0], sig_matrix_15[:, 1], marker=',', color='black', s=0.03)

ax6 = plt.subplot(2, 3, 6)
ax6.set_title(r'$\bf{(f)}$'+' SSTA, Lead=18 month (JJA) ', loc='left')
m6 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m6.fillcontinents(color='0.9')
m6.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m6(LON, LAT)
a6 = m6.contourf(LON, LAT, thetao_18, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax6.set_yticks(np.arange(-60, 61, 30))
ax6.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax6.set_xticks(np.arange(0, 361, 60))
ax6.set_xticklabels(['0$^{\circ}$', '60$^{\circ}$E', '120$^{\circ}$E', '180$^{\circ}$', '120$^{\circ}$W', '60$^{\circ}$W', '0$^{\circ}$'])
ax6.scatter(sig_matrix_18[:, 0], sig_matrix_18[:, 1], marker=',', color='black', s=0.03)

plt.tight_layout()
plt.subplots_adjust(left=None, bottom=None, right=None, top=None, wspace=0.15, hspace=0.3)
cb = fig.colorbar(a1, ax=[ax1, ax2, ax3, ax4, ax5, ax6],
                  orientation='vertical', shrink=0.95, pad=0.02)
tick_locator = ticker.MaxNLocator(nbins=7)
cb.locator = tick_locator
cb.set_ticks(np.linspace(-3, 3, 7))
cb.set_ticklabels(np.linspace(-3, 3, 7))
cb.update_ticks()

plt.savefig("./ElNino_state.pdf", dpi=500, bbox_inches='tight')
plt.show()