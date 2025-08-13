import matplotlib.pyplot as plt
import numpy as np
import math
import matplotlib.colors as colors
from mpl_toolkits.basemap import Basemap
import matplotlib.ticker as ticker
import matplotlib as mpl

forecast = np.load('LaNina_case_forecast.npz')
nino_index = forecast['nino_index']
lead6_index = forecast['lead6_index']
lead12_index = forecast['lead12_index']
lead18_index = forecast['lead18_index']
lead24_index = forecast['lead24_index']

plt.figure()
plt.rcParams['font.family'] = 'Times New Roman'
mpl.rcParams['mathtext.fontset'] = 'custom'
mpl.rcParams['mathtext.rm'] = 'Times New Roman'
mpl.rcParams['mathtext.it'] = 'Times New Roman:italic'
mpl.rcParams['mathtext.bf'] = 'Times New Roman:bold'
plt.rcParams['font.size'] = '10'
fig = plt.figure(figsize=(12, 12))
ax1 = plt.subplot(5, 1, 1)
ax1.set_title(r'$\bf{(a)}$', loc='left')
ax1.plot(nino_index, label="Observation", linewidth=1.5, color='k')
ax1.plot(lead6_index, marker='o', label="Lead-6", linestyle='--', linewidth=1.5, markersize='3', color='#1f77b4')
ax1.plot(lead12_index, marker='o', label="Lead-12", linestyle='--', linewidth=1.5, markersize='3', color='#ff7f0e')
ax1.plot(lead18_index, marker='o', label="Lead-18", linestyle='--', linewidth=1.5, markersize='3', color='#2ca02c')
ax1.plot(lead24_index, marker='o', label="Lead-24", linestyle='--', linewidth=1.5, markersize='3', color='#d62728')
ax1.axvline(x=3, linestyle='--', color='k', linewidth=1)
ax1.axvline(x=15, linestyle='--', color='k', linewidth=1)
ax1.set_xlim([0, 24])
ax1.set_ylim([-2, 2])
ax1.set_xticks(np.arange(0, 25, 3))
ax1.set_xticklabels(['Jul\n2020', 'Oct', 'Jan\n2021', 'Mar', 'Jul', 'Oct', 'Jan\n2022', 'Mar', 'Jul'])
ax1.set_yticks(np.arange(-2, 2.1, 1))
ax1.set_yticklabels(np.arange(-2, 2.1, 1, dtype=int))
ax1.set_ylabel('Niño 3.4 index ($^{\circ}$C)')
ax1.legend(loc='best', frameon=False)

thetao_202101_plot = forecast['thetao_202101_plot']
thetao_202102_plot = forecast['thetao_202102_plot']
thetao_202103_plot = forecast['thetao_202103_plot']
thetao_202104_plot = forecast['thetao_202104_plot']
thetao_202105_plot = forecast['thetao_202105_plot']
thetao_202106_plot = forecast['thetao_202106_plot']
thetao_202107_plot = forecast['thetao_202107_plot']
thetao_202108_plot = forecast['thetao_202108_plot']
thetao_202109_plot = forecast['thetao_202109_plot']
thetao_202110_plot = forecast['thetao_202110_plot']
thetao_202111_plot = forecast['thetao_202111_plot']
thetao_202112_plot = forecast['thetao_202112_plot']
longitude = forecast['longitude']
latitude = forecast['latitude']
fill_value = forecast['fill_value']

thetao_202101_plot = np.where(np.isnan(thetao_202101_plot), fill_value, thetao_202101_plot)
thetao_202102_plot = np.where(np.isnan(thetao_202102_plot), fill_value, thetao_202102_plot)
thetao_202103_plot = np.where(np.isnan(thetao_202103_plot), fill_value, thetao_202103_plot)
thetao_202104_plot = np.where(np.isnan(thetao_202104_plot), fill_value, thetao_202104_plot)
thetao_202105_plot = np.where(np.isnan(thetao_202105_plot), fill_value, thetao_202105_plot)
thetao_202106_plot = np.where(np.isnan(thetao_202106_plot), fill_value, thetao_202106_plot)
thetao_202107_plot = np.where(np.isnan(thetao_202107_plot), fill_value, thetao_202107_plot)
thetao_202108_plot = np.where(np.isnan(thetao_202108_plot), fill_value, thetao_202108_plot)
thetao_202109_plot = np.where(np.isnan(thetao_202109_plot), fill_value, thetao_202109_plot)
thetao_202110_plot = np.where(np.isnan(thetao_202110_plot), fill_value, thetao_202110_plot)
thetao_202111_plot = np.where(np.isnan(thetao_202111_plot), fill_value, thetao_202111_plot)
thetao_202112_plot = np.where(np.isnan(thetao_202112_plot), fill_value, thetao_202112_plot)


thetao_min = min(np.nanmin(thetao_202101_plot), np.nanmin(thetao_202102_plot), np.nanmin(thetao_202103_plot),
                 np.nanmin(thetao_202104_plot), np.nanmin(thetao_202105_plot), np.nanmin(thetao_202106_plot),
                 np.nanmin(thetao_202107_plot), np.nanmin(thetao_202108_plot), np.nanmin(thetao_202109_plot),
                 np.nanmin(thetao_202110_plot), np.nanmin(thetao_202111_plot), np.nanmin(thetao_202112_plot)
                 )
thetao_max = max(np.nanmax(thetao_202101_plot), np.nanmax(thetao_202102_plot), np.nanmax(thetao_202103_plot),
                 np.nanmax(thetao_202104_plot), np.nanmax(thetao_202105_plot), np.nanmax(thetao_202106_plot),
                 np.nanmax(thetao_202107_plot), np.nanmax(thetao_202108_plot), np.nanmax(thetao_202109_plot),
                 np.nanmax(thetao_202110_plot), np.nanmax(thetao_202111_plot), np.nanmax(thetao_202112_plot)
                 )
print('thetao')
print(thetao_min, thetao_max)
print(math.floor(thetao_min), math.ceil(thetao_max))
thetao_norm = colors.Normalize(vmin=-3.4, vmax=4.4)

LON, LAT = np.meshgrid(longitude, latitude)
levels = np.linspace(-3.4, 4.4, 100)
extend = 'both'
cmap = 'turbo'

ax2 = plt.subplot(5, 3, 4)
ax2.set_title(r'$\bf{(b)}$ Jan 2021', loc='left')
m2 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m2.fillcontinents(color='0.9')
m2.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m2(LON, LAT)
a2 = m2.contourf(LON, LAT, thetao_202101_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax2.set_yticks(np.arange(-30, 31, 15))
ax2.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax2.set_xticks(np.arange(120, 271, 30))
ax2.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])


ax3 = plt.subplot(5, 3, 5)
ax3.set_title(r'$\bf{(c)}$ Feb 2021', loc='left')
m3 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m3.fillcontinents(color='0.9')
m3.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m3(LON, LAT)
a3 = m3.contourf(LON, LAT, thetao_202102_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax3.set_yticks(np.arange(-30, 31, 15))
ax3.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax3.set_xticks(np.arange(120, 271, 30))
ax3.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax4 = plt.subplot(5, 3, 6)
ax4.set_title(r'$\bf{(d)}$ Mar 2021', loc='left')
m4 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m4.fillcontinents(color='0.9')
m4.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m4(LON, LAT)
a4 = m4.contourf(LON, LAT, thetao_202103_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax4.set_yticks(np.arange(-30, 31, 15))
ax4.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax4.set_xticks(np.arange(120, 271, 30))
ax4.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax5 = plt.subplot(5, 3, 7)
ax5.set_title(r'$\bf{(e)}$ Apr 2021', loc='left')
m5 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m5.fillcontinents(color='0.9')
m5.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m5(LON, LAT)
a5 = m5.contourf(LON, LAT, thetao_202104_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax5.set_yticks(np.arange(-30, 31, 15))
ax5.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax5.set_xticks(np.arange(120, 271, 30))
ax5.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax6 = plt.subplot(5, 3, 8)
ax6.set_title(r'$\bf{(f)}$ May 2021', loc='left')
m6 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m6.fillcontinents(color='0.9')
m6.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m6(LON, LAT)
a6 = m6.contourf(LON, LAT, thetao_202105_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax6.set_yticks(np.arange(-30, 31, 15))
ax6.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax6.set_xticks(np.arange(120, 271, 30))
ax6.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax7 = plt.subplot(5, 3, 9)
ax7.set_title(r'$\bf{(g)}$ Jun 2021', loc='left')
m7 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m7.fillcontinents(color='0.9')
m7.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m7(LON, LAT)
a7 = m7.contourf(LON, LAT, thetao_202106_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax7.set_yticks(np.arange(-30, 31, 15))
ax7.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax7.set_xticks(np.arange(120, 271, 30))
ax7.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax8 = plt.subplot(5, 3, 10)
ax8.set_title(r'$\bf{(h)}$ Jul 2021', loc='left')
m8 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m8.fillcontinents(color='0.9')
m8.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m8(LON, LAT)
a8 = m8.contourf(LON, LAT, thetao_202107_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax8.set_yticks(np.arange(-30, 31, 15))
ax8.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax8.set_xticks(np.arange(120, 271, 30))
ax8.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax9 = plt.subplot(5, 3, 11)
ax9.set_title(r'$\bf{(i)}$ Aug 2021', loc='left')
m9 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m9.fillcontinents(color='0.9')
m9.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m9(LON, LAT)
a9 = m9.contourf(LON, LAT, thetao_202108_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax9.set_yticks(np.arange(-30, 31, 15))
ax9.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax9.set_xticks(np.arange(120, 271, 30))
ax9.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax10 = plt.subplot(5, 3, 12)
ax10.set_title(r'$\bf{(j)}$ Sep 2021', loc='left')
m10 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m10.fillcontinents(color='0.9')
m10.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m10(LON, LAT)
a10 = m10.contourf(LON, LAT, thetao_202109_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax10.set_yticks(np.arange(-30, 31, 15))
ax10.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax10.set_xticks(np.arange(120, 271, 30))
ax10.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax11 = plt.subplot(5, 3, 13)
ax11.set_title(r'$\bf{(k)}$ Oct 2021', loc='left')
m11 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m11.fillcontinents(color='0.9')
m11.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m11(LON, LAT)
a11 = m11.contourf(LON, LAT, thetao_202110_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax11.set_yticks(np.arange(-30, 31, 15))
ax11.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax11.set_xticks(np.arange(120, 271, 30))
ax11.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax12 = plt.subplot(5, 3, 14)
ax12.set_title(r'$\bf{(l)}$ Nov 2021', loc='left')
m12 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m12.fillcontinents(color='0.9')
m12.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m12(LON, LAT)
a12 = m12.contourf(LON, LAT, thetao_202111_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax12.set_yticks(np.arange(-30, 31, 15))
ax12.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax12.set_xticks(np.arange(120, 271, 30))
ax12.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax13 = plt.subplot(5, 3, 15)
ax13.set_title(r'$\bf{(m)}$ Dec 2021', loc='left')
m13 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m13.fillcontinents(color='0.9')
m13.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m13(LON, LAT)
a13 = m13.contourf(LON, LAT, thetao_202112_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax13.set_yticks(np.arange(-30, 31, 15))
ax13.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax13.set_xticks(np.arange(120, 271, 30))
ax13.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

plt.tight_layout()
plt.subplots_adjust(left=None, bottom=None, right=None, top=None, wspace=0.17, hspace=0.3)
cb = fig.colorbar(a2, ax=[ax2, ax3, ax4, ax5, ax6, ax7, ax8, ax9, ax10, ax11, ax12, ax13],
                  orientation='horizontal', shrink=0.5, aspect=40, pad=0.05)
tick_locator = ticker.MaxNLocator(nbins=11)
cb.locator = tick_locator
cb.set_ticks(np.linspace(-3, 4, 8))
cb.set_ticklabels(np.linspace(-3, 4, 8))
cb.update_ticks()

plt.savefig('./LaNina_case_forecast.pdf', dpi=500, bbox_inches='tight')
plt.show()