import matplotlib.pyplot as plt
import numpy as np
import math
import matplotlib.colors as colors
from mpl_toolkits.basemap import Basemap
import matplotlib.ticker as ticker
import matplotlib as mpl


forecast = np.load('ElNino_case_forecast.npz')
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
ax1.set_ylim([-2, 3])
ax1.set_xticks(np.arange(0, 25, 3))
ax1.set_xticklabels(['Oct\n2014', 'Jan\n2015', 'Mar', 'Jul', 'Oct', 'Jan\n2016', 'Mar', 'Jul', 'Oct'])
ax1.set_ylabel('Niño 3.4 index ($^{\circ}$C)')
ax1.legend(loc='best', frameon=False)

thetao_201504_plot = forecast['thetao_201504_plot']
thetao_201505_plot = forecast['thetao_201505_plot']
thetao_201506_plot = forecast['thetao_201506_plot']
thetao_201507_plot = forecast['thetao_201507_plot']
thetao_201508_plot = forecast['thetao_201508_plot']
thetao_201509_plot = forecast['thetao_201509_plot']
thetao_201510_plot = forecast['thetao_201510_plot']
thetao_201511_plot = forecast['thetao_201511_plot']
thetao_201512_plot = forecast['thetao_201512_plot']
thetao_201601_plot = forecast['thetao_201601_plot']
thetao_201602_plot = forecast['thetao_201602_plot']
thetao_201603_plot = forecast['thetao_201603_plot']
longitude = forecast['longitude']
latitude = forecast['latitude']
fill_value = forecast['fill_value']

thetao_201504_plot = np.where(np.isnan(thetao_201504_plot), fill_value, thetao_201504_plot)
thetao_201505_plot = np.where(np.isnan(thetao_201505_plot), fill_value, thetao_201505_plot)
thetao_201506_plot = np.where(np.isnan(thetao_201506_plot), fill_value, thetao_201506_plot)
thetao_201507_plot = np.where(np.isnan(thetao_201507_plot), fill_value, thetao_201507_plot)
thetao_201508_plot = np.where(np.isnan(thetao_201508_plot), fill_value, thetao_201508_plot)
thetao_201509_plot = np.where(np.isnan(thetao_201509_plot), fill_value, thetao_201509_plot)
thetao_201510_plot = np.where(np.isnan(thetao_201510_plot), fill_value, thetao_201510_plot)
thetao_201511_plot = np.where(np.isnan(thetao_201511_plot), fill_value, thetao_201511_plot)
thetao_201512_plot = np.where(np.isnan(thetao_201512_plot), fill_value, thetao_201512_plot)
thetao_201601_plot = np.where(np.isnan(thetao_201601_plot), fill_value, thetao_201601_plot)
thetao_201602_plot = np.where(np.isnan(thetao_201602_plot), fill_value, thetao_201602_plot)
thetao_201603_plot = np.where(np.isnan(thetao_201603_plot), fill_value, thetao_201603_plot)

thetao_min = min(np.nanmin(thetao_201504_plot), np.nanmin(thetao_201505_plot), np.nanmin(thetao_201506_plot),
                 np.nanmin(thetao_201507_plot), np.nanmin(thetao_201508_plot), np.nanmin(thetao_201509_plot),
                 np.nanmin(thetao_201510_plot), np.nanmin(thetao_201511_plot), np.nanmin(thetao_201512_plot),
                 np.nanmin(thetao_201601_plot), np.nanmin(thetao_201602_plot), np.nanmin(thetao_201603_plot)
                 )
thetao_max = max(np.nanmax(thetao_201504_plot), np.nanmax(thetao_201505_plot), np.nanmax(thetao_201506_plot),
                 np.nanmax(thetao_201507_plot), np.nanmax(thetao_201508_plot), np.nanmax(thetao_201509_plot),
                 np.nanmax(thetao_201510_plot), np.nanmax(thetao_201511_plot), np.nanmax(thetao_201512_plot),
                 np.nanmax(thetao_201601_plot), np.nanmax(thetao_201602_plot), np.nanmax(thetao_201603_plot)
                 )
print('thetao')
print(thetao_min, thetao_max)
print(math.floor(thetao_min), math.ceil(thetao_max))
thetao_norm = colors.Normalize(vmin=-3.4, vmax=3.4)

LON, LAT = np.meshgrid(longitude, latitude)
levels = np.linspace(-3.4, 3.4, 100)
extend = 'both'
cmap = 'turbo'

ax2 = plt.subplot(5, 3, 4)
ax2.set_title(r'$\bf{(b)}$ Apr 2015', loc='left')
m2 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m2.fillcontinents(color='0.9')
m2.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m2(LON, LAT)
a2 = m2.contourf(LON, LAT, thetao_201504_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax2.set_yticks(np.arange(-30, 31, 15))
ax2.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax2.set_xticks(np.arange(120, 271, 30))
ax2.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax3 = plt.subplot(5, 3, 5)
ax3.set_title(r'$\bf{(c)}$ May 2015', loc='left')
m3 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m3.fillcontinents(color='0.9')
m3.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m3(LON, LAT)
a3 = m3.contourf(LON, LAT, thetao_201505_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax3.set_yticks(np.arange(-30, 31, 15))
ax3.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax3.set_xticks(np.arange(120, 271, 30))
ax3.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax4 = plt.subplot(5, 3, 6)
ax4.set_title(r'$\bf{(d)}$ Jun 2015', loc='left')
m4 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m4.fillcontinents(color='0.9')
m4.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m4(LON, LAT)
a4 = m4.contourf(LON, LAT, thetao_201506_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax4.set_yticks(np.arange(-30, 31, 15))
ax4.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax4.set_xticks(np.arange(120, 271, 30))
ax4.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax5 = plt.subplot(5, 3, 7)
ax5.set_title(r'$\bf{(e)}$ Jul 2015', loc='left')
m5 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m5.fillcontinents(color='0.9')
m5.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m5(LON, LAT)
a5 = m5.contourf(LON, LAT, thetao_201507_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax5.set_yticks(np.arange(-30, 31, 15))
ax5.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax5.set_xticks(np.arange(120, 271, 30))
ax5.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax6 = plt.subplot(5, 3, 8)
ax6.set_title(r'$\bf{(f)}$ Aug 2015', loc='left')
m6 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m6.fillcontinents(color='0.9')
m6.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m6(LON, LAT)
a6 = m6.contourf(LON, LAT, thetao_201508_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax6.set_yticks(np.arange(-30, 31, 15))
ax6.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax6.set_xticks(np.arange(120, 271, 30))
ax6.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax7 = plt.subplot(5, 3, 9)
ax7.set_title(r'$\bf{(g)}$ Sep 2015', loc='left')
m7 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m7.fillcontinents(color='0.9')
m7.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m7(LON, LAT)
a7 = m7.contourf(LON, LAT, thetao_201509_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax7.set_yticks(np.arange(-30, 31, 15))
ax7.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax7.set_xticks(np.arange(120, 271, 30))
ax7.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax8 = plt.subplot(5, 3, 10)
ax8.set_title(r'$\bf{(h)}$ Oct 2015', loc='left')
m8 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m8.fillcontinents(color='0.9')
m8.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m8(LON, LAT)
a8 = m8.contourf(LON, LAT, thetao_201510_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax8.set_yticks(np.arange(-30, 31, 15))
ax8.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax8.set_xticks(np.arange(120, 271, 30))
ax8.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax9 = plt.subplot(5, 3, 11)
ax9.set_title(r'$\bf{(i)}$ Nov 2015', loc='left')
m9 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m9.fillcontinents(color='0.9')
m9.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m9(LON, LAT)
a9 = m9.contourf(LON, LAT, thetao_201511_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax9.set_yticks(np.arange(-30, 31, 15))
ax9.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax9.set_xticks(np.arange(120, 271, 30))
ax9.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax10 = plt.subplot(5, 3, 12)
ax10.set_title(r'$\bf{(j)}$ Dec 2015', loc='left')
m10 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m10.fillcontinents(color='0.9')
m10.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m10(LON, LAT)
a10 = m10.contourf(LON, LAT, thetao_201512_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax10.set_yticks(np.arange(-30, 31, 15))
ax10.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax10.set_xticks(np.arange(120, 271, 30))
ax10.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax11 = plt.subplot(5, 3, 13)
ax11.set_title(r'$\bf{(k)}$ Jan 2016', loc='left')
m11 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m11.fillcontinents(color='0.9')
m11.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m11(LON, LAT)
a11 = m11.contourf(LON, LAT, thetao_201601_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax11.set_yticks(np.arange(-30, 31, 15))
ax11.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax11.set_xticks(np.arange(120, 271, 30))
ax11.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax12 = plt.subplot(5, 3, 14)
ax12.set_title(r'$\bf{(l)}$ Feb 2016', loc='left')
m12 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m12.fillcontinents(color='0.9')
m12.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m12(LON, LAT)
a12 = m12.contourf(LON, LAT, thetao_201602_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax12.set_yticks(np.arange(-30, 31, 15))
ax12.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax12.set_xticks(np.arange(120, 271, 30))
ax12.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

ax13 = plt.subplot(5, 3, 15)
ax13.set_title(r'$\bf{(m)}$ Mar 2016', loc='left')
m13 = Basemap(llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=195, lat_0=0)
m13.fillcontinents(color='0.9')
m13.drawcoastlines(linewidth=0.45, color='black')
LON, LAT = m13(LON, LAT)
a13 = m13.contourf(LON, LAT, thetao_201603_plot, levels=levels, cmap=cmap, extend=extend, norm=thetao_norm)
ax13.set_yticks(np.arange(-30, 31, 15))
ax13.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax13.set_xticks(np.arange(120, 271, 30))
ax13.set_xticklabels(['120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$', '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W'])

plt.tight_layout()
plt.subplots_adjust(left=None, bottom=None, right=None, top=None, wspace=0.17, hspace=0.3)
cb = fig.colorbar(a2, ax=[ax2, ax3, ax4, ax5, ax6, ax7, ax8, ax9, ax10, ax11, ax12, ax13],
                  orientation='horizontal', shrink=0.5, aspect=40, pad=0.05)
tick_locator = ticker.MaxNLocator(nbins=10)
cb.locator = tick_locator
cb.set_ticks(np.linspace(-3, 3, 7))
cb.set_ticklabels(np.linspace(-3, 3, 7))
cb.update_ticks()

plt.savefig('./ElNino_case_forecast.pdf', dpi=500, bbox_inches='tight')
plt.show()