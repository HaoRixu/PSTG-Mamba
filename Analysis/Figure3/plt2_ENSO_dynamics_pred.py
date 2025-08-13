import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap
import matplotlib.ticker as ticker
import matplotlib.colors as colors
import matplotlib as mpl

thetao = np.load('ENSO_dynamics_pred.npz')
thetao_3 = thetao['thetao_3']
thetao_6 = thetao['thetao_6']
thetao_9 = thetao['thetao_9']
thetao_12 = thetao['thetao_12']
thetao_15 = thetao['thetao_15']
thetao_18 = thetao['thetao_18']
latitude = thetao['latitude']
longitude = thetao['longitude']
fill_value = thetao['fill_value'].item()

thetao_3 = np.where(thetao_3 == fill_value, np.nan, thetao_3)
thetao_6 = np.where(thetao_6 == fill_value, np.nan, thetao_6)
thetao_9 = np.where(thetao_9 == fill_value, np.nan, thetao_9)
thetao_12 = np.where(thetao_12 == fill_value, np.nan, thetao_12)
thetao_15 = np.where(thetao_15 == fill_value, np.nan, thetao_15)
thetao_18 = np.where(thetao_18 == fill_value, np.nan, thetao_18)

thetao_norm = colors.Normalize(vmin=0, vmax=1)

LON, LAT = np.meshgrid(longitude, latitude)

plt.rcParams['font.family'] = 'Times New Roman'
mpl.rcParams['mathtext.fontset'] = 'custom'
mpl.rcParams['mathtext.rm'] = 'Times New Roman'
mpl.rcParams['mathtext.it'] = 'Times New Roman:italic'
mpl.rcParams['mathtext.bf'] = 'Times New Roman:bold'
plt.rcParams['font.size'] = '10'
levels = np.linspace(0, 1, 50)
extend = 'neither'
cmap = 'OrRd'

fig = plt.figure(figsize=(19, 5))

ax1 = plt.subplot(2, 3, 1)
ax1.set_title(r'$\bf{(g)}$'+' SSTA, Lead=3 month', loc='left')
m1 = Basemap(projection='cyl', llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=180, lat_0=0)
m1.fillcontinents(color='0.9')
m1.drawcoastlines(linewidth=0.45, color='black')
a1 = m1.contourf(LON, LAT, thetao_3, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax1.set_yticks(np.arange(-30, 31, 15))
ax1.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax1.set_xticks(np.arange(120, 271, 15))
ax1.set_xticklabels(['120$^{\circ}$', '135$^{\circ}$E', '150$^{\circ}$E', '165$^{\circ}$E', '180$^{\circ}$',
                     '165$^{\circ}$W', '150$^{\circ}$W', '135$^{\circ}$W', '120$^{\circ}$W', '105$^{\circ}$W', '90$^{\circ}$W'])
ax1.arrow(170, 0, 20, 0, width=0.5, head_width=2.0, color='k')
ax1.arrow(170, -5, 20, 0, width=0.5, head_width=2.0, color='k')
ax1.arrow(170, -10, 20, 0, width=0.5, head_width=2.0, color='k')
ax1.arrow(170, 5, 20, 0, width=0.5, head_width=2.0, color='k')


ax2 = plt.subplot(2, 3, 2)
ax2.set_title(r'$\bf{(h)}$'+' SSTA, Lead=6 month', loc='left')
m2 = Basemap(projection='cyl', llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=180, lat_0=0)
m2.fillcontinents(color='0.9')
m2.drawcoastlines(linewidth=0.45, color='black')
a2 = m2.contourf(LON, LAT, thetao_6, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax2.set_yticks(np.arange(-30, 31, 15))
ax2.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax2.set_xticks(np.arange(120, 271, 15))
ax2.set_xticklabels(['120$^{\circ}$', '135$^{\circ}$E', '150$^{\circ}$E', '165$^{\circ}$E', '180$^{\circ}$',
                     '165$^{\circ}$W', '150$^{\circ}$W', '135$^{\circ}$W', '120$^{\circ}$W', '105$^{\circ}$W', '90$^{\circ}$W'])
ax2.arrow(185, 0, 20, 0, width=0.5, head_width=2.0, color='k')
ax2.arrow(185, -5, 20, 0, width=0.5, head_width=2.0, color='k')
ax2.arrow(185, 5, 20, 0, width=0.5, head_width=2.0, color='k')

ax3 = plt.subplot(2, 3, 3)
ax3.set_title(r'$\bf{(i)}$'+' SSTA, Lead=9 month', loc='left')
m3 = Basemap(projection='cyl', llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=180, lat_0=0)
m3.fillcontinents(color='0.9')
m3.drawcoastlines(linewidth=0.45, color='black')
a3 = m3.contourf(LON, LAT, thetao_9, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax3.set_yticks(np.arange(-30, 31, 15))
ax3.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax3.set_xticks(np.arange(120, 271, 15))
ax3.set_xticklabels(['120$^{\circ}$', '135$^{\circ}$E', '150$^{\circ}$E', '165$^{\circ}$E', '180$^{\circ}$',
                     '165$^{\circ}$W', '150$^{\circ}$W', '135$^{\circ}$W', '120$^{\circ}$W', '105$^{\circ}$W', '90$^{\circ}$W'])
ax3.arrow(220, 0, 20, 0, width=0.5, head_width=2.0, color='k')
ax3.arrow(220, -5, 20, 0, width=0.5, head_width=2.0, color='k')
ax3.arrow(220, 5, 20, 0, width=0.5, head_width=2.0, color='k')

ax4 = plt.subplot(2, 3, 4)
ax4.set_title(r'$\bf{(j)}$'+' SSTA, Lead=12 month', loc='left')
m4 = Basemap(projection='cyl', llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=180, lat_0=0)
m4.fillcontinents(color='0.9')
m4.drawcoastlines(linewidth=0.45, color='black')
a4 = m4.contourf(LON, LAT, thetao_12, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax4.set_yticks(np.arange(-30, 31, 15))
ax4.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax4.set_xticks(np.arange(120, 271, 15))
ax4.set_xticklabels(['120$^{\circ}$', '135$^{\circ}$E', '150$^{\circ}$E', '165$^{\circ}$E', '180$^{\circ}$',
                     '165$^{\circ}$W', '150$^{\circ}$W', '135$^{\circ}$W', '120$^{\circ}$W', '105$^{\circ}$W', '90$^{\circ}$W'])
ax4.arrow(215, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax4.arrow(220, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax4.arrow(225, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax4.arrow(230, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax4.arrow(235, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax4.arrow(245, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax4.arrow(250, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax4.arrow(255, 0, 0, 10, width=0.5, head_width=2.0, color='k')

ax5 = plt.subplot(2, 3, 5)
ax5.set_title(r'$\bf{(k)}$'+' SSTA, Lead=15 month', loc='left')
m5 = Basemap(projection='cyl', llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=180, lat_0=0)
m5.fillcontinents(color='0.9')
m5.drawcoastlines(linewidth=0.45, color='black')
a5 = m5.contourf(LON, LAT, thetao_15, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax5.set_yticks(np.arange(-30, 31, 15))
ax5.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax5.set_xticks(np.arange(120, 271, 15))
ax5.set_xticklabels(['120$^{\circ}$', '135$^{\circ}$E', '150$^{\circ}$E', '165$^{\circ}$E', '180$^{\circ}$',
                     '165$^{\circ}$W', '150$^{\circ}$W', '135$^{\circ}$W', '120$^{\circ}$W', '105$^{\circ}$W', '90$^{\circ}$W'])
ax5.arrow(220, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax5.arrow(225, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax5.arrow(230, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax5.arrow(235, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax5.arrow(240, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax5.arrow(245, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax5.arrow(250, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax5.arrow(255, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax5.arrow(210, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax5.arrow(215, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax5.arrow(220, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax5.arrow(225, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax5.arrow(230, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax5.arrow(235, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax5.arrow(240, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax5.arrow(245, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax5.arrow(250, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax5.arrow(255, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax5.arrow(260, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax5.arrow(265, 0, 0, -10, width=0.5, head_width=2.0, color='k')

ax6 = plt.subplot(2, 3, 6)
ax6.set_title(r'$\bf{(l)}$'+' SSTA, Lead=18 month', loc='left')
m6 = Basemap(projection='cyl', llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=180, lat_0=0)
m6.fillcontinents(color='0.9')
m6.drawcoastlines(linewidth=0.45, color='black')
a6_ = m6.contourf(LON, LAT, thetao_18, levels=levels, cmap=cmap, extend=extend)
ax6.set_yticks(np.arange(-30, 31, 15))
ax6.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax6.set_xticks(np.arange(120, 271, 15))
ax6.set_xticklabels(['120$^{\circ}$', '135$^{\circ}$E', '150$^{\circ}$E', '165$^{\circ}$E', '180$^{\circ}$',
                     '165$^{\circ}$W', '150$^{\circ}$W', '135$^{\circ}$W', '120$^{\circ}$W', '105$^{\circ}$W', '90$^{\circ}$W'])
ax6.arrow(220, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax6.arrow(225, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax6.arrow(230, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax6.arrow(235, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax6.arrow(240, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax6.arrow(245, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax6.arrow(250, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax6.arrow(255, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax6.arrow(215, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax6.arrow(220, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax6.arrow(225, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax6.arrow(230, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax6.arrow(235, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax6.arrow(240, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax6.arrow(245, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax6.arrow(250, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax6.arrow(255, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax6.arrow(260, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax6.arrow(265, -5, 0, -10, width=0.5, head_width=2.0, color='k')

plt.tight_layout()
plt.subplots_adjust(wspace=0.1, hspace=0.05)
plt.tight_layout()
plt.subplots_adjust(left=None, bottom=None, right=None, top=None, wspace=0.2, hspace=0.3)
cb = fig.colorbar(a1, ax=[ax1, ax2, ax3, ax4, ax5, ax6],
                  orientation='vertical', shrink=1, pad=0.02)
tick_locator = ticker.MaxNLocator(nbins=6)
cb.locator = tick_locator
cb.set_ticks(np.linspace(0, 1, 6))
cb.set_ticklabels([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
cb.update_ticks()

plt.savefig("./ENSO_dynamics_pred.pdf", dpi=500, bbox_inches='tight')
plt.show()

