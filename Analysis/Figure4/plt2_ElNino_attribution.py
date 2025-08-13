import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap
import matplotlib.ticker as ticker
import matplotlib.colors as colors
import math
import matplotlib as mpl

ElNino_attribution = np.load('ElNino_attribution.npz')
attribution_3 = ElNino_attribution['attribution_3']
attribution_6 = ElNino_attribution['attribution_6']
attribution_9 = ElNino_attribution['attribution_9']
attribution_12 = ElNino_attribution['attribution_12']
attribution_15 = ElNino_attribution['attribution_15']
attribution_18 = ElNino_attribution['attribution_18']
longitude = ElNino_attribution['longitude']
latitude = ElNino_attribution['latitude']
fill_value = ElNino_attribution['fill_value'].item()

attribution_3 = np.where(attribution_3 == fill_value, np.nan, attribution_3)
attribution_6 = np.where(attribution_6 == fill_value, np.nan, attribution_6)
attribution_9 = np.where(attribution_9 == fill_value, np.nan, attribution_9)
attribution_12 = np.where(attribution_12 == fill_value, np.nan, attribution_12)
attribution_15 = np.where(attribution_15 == fill_value, np.nan, attribution_15)
attribution_18 = np.where(attribution_18 == fill_value, np.nan, attribution_18)

attribution_min = min(np.nanmin(attribution_3), np.nanmin(attribution_6), np.nanmin(attribution_9),
                 np.nanmin(attribution_12), np.nanmin(attribution_15), np.nanmin(attribution_18)
                 )
attribution_max = max(np.nanmax(attribution_3), np.nanmax(attribution_6), np.nanmax(attribution_9),
                 np.nanmax(attribution_12), np.nanmax(attribution_15), np.nanmax(attribution_18)
                 )
print('thetao')
print(attribution_min, attribution_max)
print(math.floor(attribution_min), math.ceil(attribution_max))
thetao_norm = colors.Normalize(vmin=math.floor(attribution_min), vmax=math.ceil(attribution_max))

lon_min, lon_max = 0, 360
lat_min, lat_max = -60, 60

LON, LAT = np.meshgrid(longitude, latitude)

plt.rcParams['font.family'] = 'Times New Roman'   # 设置字体样式 Times New Roman, Helvetica
mpl.rcParams['mathtext.fontset'] = 'custom'
mpl.rcParams['mathtext.rm'] = 'Times New Roman'
mpl.rcParams['mathtext.it'] = 'Times New Roman:italic'
mpl.rcParams['mathtext.bf'] = 'Times New Roman:bold'
plt.rcParams['font.size'] = '6'
# mpl.rc('axes', lw=0.6)  # 调整子图边框的线宽
levels = np.linspace(math.floor(attribution_min), math.ceil(attribution_max), 21)
extend = 'neither'  # neither both
cmap = 'OrRd'

fig = plt.figure(figsize=(12, 3), dpi=500)

ax1 = plt.subplot(2, 3, 1)
ax1.set_title(r'$\bf{(g)}$'+' Attributions, Lead=3 month (SON) ', loc='left')
m1 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m1.fillcontinents(color='0.9')
m1.drawcoastlines(linewidth=0.45, color='black')
a1 = m1.imshow(attribution_3, cmap=cmap, norm=thetao_norm, extent=[lon_min, lon_max, lat_min, lat_max], zorder=1)
ax1.set_yticks(np.arange(-60, 61, 30))
ax1.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax1.set_xticks(np.arange(0, 361, 60))
ax1.set_xticklabels(['0$^{\circ}$', '60$^{\circ}$E', '120$^{\circ}$E', '180$^{\circ}$', '120$^{\circ}$W', '60$^{\circ}$W', '0$^{\circ}$'])

ax2 = plt.subplot(2, 3, 2)
ax2.set_title(r'$\bf{(h)}$'+' Attributions, Lead=6 month (JJA) ', loc='left')
m2 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m2.fillcontinents(color='0.9')
m2.drawcoastlines(linewidth=0.45, color='black')
# a2 = m2.contourf(LON, LAT, thetao_lead_3, levels=levels, cmap='jet', extend=extend, norm=thetao_norm)
a2 = m2.imshow(attribution_6, cmap=cmap, norm=thetao_norm, extent=[lon_min, lon_max, lat_min, lat_max], zorder=1)
ax2.set_yticks(np.arange(-60, 61, 30))
ax2.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax2.set_xticks(np.arange(0, 361, 60))
ax2.set_xticklabels(['0$^{\circ}$', '60$^{\circ}$E', '120$^{\circ}$E', '180$^{\circ}$', '120$^{\circ}$W', '60$^{\circ}$W', '0$^{\circ}$'])

ax3 = plt.subplot(2, 3, 3)
ax3.set_title(r'$\bf{(i)}$'+' Attributions, Lead=9 month (MAM) ', loc='left')
m3 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m3.fillcontinents(color='0.9')
m3.drawcoastlines(linewidth=0.45, color='black')
a3 = m3.imshow(attribution_9, cmap=cmap, norm=thetao_norm, extent=[lon_min, lon_max, lat_min, lat_max], zorder=1)
ax3.set_yticks(np.arange(-60, 61, 30))
ax3.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax3.set_xticks(np.arange(0, 361, 60))
ax3.set_xticklabels(['0$^{\circ}$', '60$^{\circ}$E', '120$^{\circ}$E', '180$^{\circ}$', '120$^{\circ}$W', '60$^{\circ}$W', '0$^{\circ}$'])

ax4 = plt.subplot(2, 3, 4)
ax4.set_title(r'$\bf{(j)}$'+' Attributions, Lead=12 month (DJF) ', loc='left')
m4 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m4.fillcontinents(color='0.9')
m4.drawcoastlines(linewidth=0.45, color='black')
a4 = m4.imshow(attribution_12, cmap=cmap, norm=thetao_norm, extent=[lon_min, lon_max, lat_min, lat_max], zorder=1)
ax4.set_yticks(np.arange(-60, 61, 30))
ax4.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax4.set_xticks(np.arange(0, 361, 60))
ax4.set_xticklabels(['0$^{\circ}$', '60$^{\circ}$E', '120$^{\circ}$E', '180$^{\circ}$', '120$^{\circ}$W', '60$^{\circ}$W', '0$^{\circ}$'])

ax5 = plt.subplot(2, 3, 5)
ax5.set_title(r'$\bf{(k)}$'+' Attributions, Lead=15 month (SON) ', loc='left')
m5 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m5.fillcontinents(color='0.9')
m5.drawcoastlines(linewidth=0.45, color='black')
a5 = m5.imshow(attribution_15, cmap=cmap, norm=thetao_norm, extent=[lon_min, lon_max, lat_min, lat_max], zorder=1)
ax5.set_yticks(np.arange(-60, 61, 30))
ax5.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax5.set_xticks(np.arange(0, 361, 60))
ax5.set_xticklabels(['0$^{\circ}$', '60$^{\circ}$E', '120$^{\circ}$E', '180$^{\circ}$', '120$^{\circ}$W', '60$^{\circ}$W', '0$^{\circ}$'])

ax6 = plt.subplot(2, 3, 6)
ax6.set_title(r'$\bf{(l)}$'+' Attributions, Lead=18 month (JJA) ', loc='left')
m6 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m6.fillcontinents(color='0.9')
m6.drawcoastlines(linewidth=0.45, color='black')
a6 = m6.imshow(attribution_18, cmap=cmap, norm=thetao_norm, extent=[lon_min, lon_max, lat_min, lat_max], zorder=1)
ax6.set_yticks(np.arange(-60, 61, 30))
ax6.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax6.set_xticks(np.arange(0, 361, 60))
ax6.set_xticklabels(['0$^{\circ}$', '60$^{\circ}$E', '120$^{\circ}$E', '180$^{\circ}$', '120$^{\circ}$W', '60$^{\circ}$W', '0$^{\circ}$'])

plt.tight_layout()
plt.subplots_adjust(left=None, bottom=None, right=None, top=None, wspace=0.15, hspace=0.3)
cb = fig.colorbar(a1, ax=[ax1, ax2, ax3, ax4, ax5, ax6],
                  orientation='vertical', shrink=0.95, pad=0.02)
tick_locator = ticker.MaxNLocator(nbins=6)
cb.locator = tick_locator
cb.set_ticks(np.linspace(0, 1, 6))
cb.set_ticklabels([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
cb.update_ticks()

plt.savefig("./ElNino_attribution.pdf", dpi=500, bbox_inches='tight')
plt.show()