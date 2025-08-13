import numpy as np
from netCDF4 import Dataset
import netCDF4 as nc
import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap
import matplotlib.ticker as ticker
import matplotlib.colors as colors
import math
import matplotlib as mpl

thetao = np.load('ENSO_dynamics_obs.npz')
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

lat_1 = 29
lat_2 = 60
lat_step = 1
lon_1 = 60
lon_2 = 136
lon_step = 1

thetao_local_3 = (thetao_3[lat_1:lat_2:lat_step, lon_1:lon_2:lon_step])
thetao_local_6 = (thetao_6[lat_1:lat_2:lat_step, lon_1:lon_2:lon_step])
thetao_local_9 = (thetao_9[lat_1:lat_2:lat_step, lon_1:lon_2:lon_step])
thetao_local_12 = (thetao_12[lat_1:lat_2:lat_step, lon_1:lon_2:lon_step])
thetao_local_15 = (thetao_15[lat_1:lat_2:lat_step, lon_1:lon_2:lon_step])
thetao_local_18 = (thetao_18[lat_1:lat_2:lat_step, lon_1:lon_2:lon_step])
latitude_local = (latitude[lat_1:lat_2:lat_step])
longitude_local = (longitude[lon_1:lon_2:lon_step])

thetao_min = min(np.nanmin(thetao_3), np.nanmin(thetao_6), np.nanmin(thetao_9), np.nanmin(thetao_12), np.nanmin(thetao_15), np.nanmin(thetao_18))
thetao_max = max(np.nanmax(thetao_3), np.nanmax(thetao_6), np.nanmax(thetao_9), np.nanmax(thetao_12), np.nanmax(thetao_15), np.nanmax(thetao_18))
print(thetao_min, thetao_max)
print(math.floor(thetao_min), math.ceil(thetao_max))
thetao_norm = colors.Normalize(vmin=math.floor(thetao_min), vmax=math.ceil(thetao_max))

LON, LAT = np.meshgrid(longitude, latitude)

plt.rcParams['font.family'] = 'Times New Roman'
mpl.rcParams['mathtext.fontset'] = 'custom'
mpl.rcParams['mathtext.rm'] = 'Times New Roman'
mpl.rcParams['mathtext.it'] = 'Times New Roman:italic'
mpl.rcParams['mathtext.bf'] = 'Times New Roman:bold'
plt.rcParams['font.size'] = '10'
levels = np.linspace(math.floor(thetao_min), math.ceil(thetao_max), 100)
extend = 'neither'
cmap = 'turbo'

fig = plt.figure(figsize=(19, 10))

ax1 = plt.subplot(4, 3, 1)
ax1.set_title(r'$\bf{(a)}$'+' SSTA, Lead=3 month', loc='left')
m1 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m1.fillcontinents(color='0.9')
m1.drawcoastlines(linewidth=0.45, color='black')
a1 = plt.contourf(LON, LAT, thetao_3, norm=thetao_norm, cmap=cmap, levels=levels)
ax1.add_patch(plt.Rectangle((120, -30), 150, 60, color="red", fill=False, linewidth=1, linestyle='dashed'))
ax1.set_yticks(np.arange(-60, 61, 30))
ax1.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax1.set_xticks(np.arange(0, 361, 30))
ax1.set_xticklabels(['0$^{\circ}$', '30$^{\circ}$E', '60$^{\circ}$E', '90$^{\circ}$E', '120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$',
                     '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W','60$^{\circ}$W', '30$^{\circ}$W','0$^{\circ}$'])

ax2 = plt.subplot(4, 3, 2)
ax2.set_title(r'$\bf{(b)}$'+' SSTA, Lead=6 month', loc='left')
m2 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m2.fillcontinents(color='0.9')
m2.drawcoastlines(linewidth=0.45, color='black')
a2 = plt.contourf(LON, LAT, thetao_6, norm=thetao_norm, cmap=cmap, levels=levels)
ax2.add_patch(plt.Rectangle((120, -30), 150, 60, color="red", fill=False, linewidth=1, linestyle='dashed'))
ax2.set_yticks(np.arange(-60, 61, 30))
ax2.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax2.set_xticks(np.arange(0, 361, 30))
ax2.set_xticklabels(['0$^{\circ}$', '30$^{\circ}$E', '60$^{\circ}$E', '90$^{\circ}$E', '120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$',
                     '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W','60$^{\circ}$W', '30$^{\circ}$W','0$^{\circ}$'])

ax3 = plt.subplot(4, 3, 3)
ax3.set_title(r'$\bf{(c)}$'+' SSTA, Lead=9 month', loc='left')
m3 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m3.fillcontinents(color='0.9')
m3.drawcoastlines(linewidth=0.45, color='black')
a3 = plt.contourf(LON, LAT, thetao_9, norm=thetao_norm, cmap=cmap, levels=levels)
ax3.add_patch(plt.Rectangle((120, -30), 150, 60, color="red", fill=False, linewidth=1, linestyle='dashed'))
ax3.set_yticks(np.arange(-60, 61, 30))
ax3.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax3.set_xticks(np.arange(0, 361, 30))
ax3.set_xticklabels(['0$^{\circ}$', '30$^{\circ}$E', '60$^{\circ}$E', '90$^{\circ}$E', '120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$',
                     '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W','60$^{\circ}$W', '30$^{\circ}$W','0$^{\circ}$'])

ax4 = plt.subplot(4, 3, 7)
ax4.set_title(r'$\bf{(d)}$'+' SSTA, Lead=12 month', loc='left')
m4 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m4.fillcontinents(color='0.9')
m4.drawcoastlines(linewidth=0.45, color='black')
a4 = plt.contourf(LON, LAT, thetao_12, norm=thetao_norm, cmap=cmap, levels=levels)
ax4.add_patch(plt.Rectangle((120, -30), 150, 60, color="red", fill=False, linewidth=1, linestyle='dashed'))
ax4.set_yticks(np.arange(-60, 61, 30))
ax4.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax4.set_xticks(np.arange(0, 361, 30))
ax4.set_xticklabels(['0$^{\circ}$', '30$^{\circ}$E', '60$^{\circ}$E', '90$^{\circ}$E', '120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$',
                     '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W','60$^{\circ}$W', '30$^{\circ}$W','0$^{\circ}$'])

ax5 = plt.subplot(4, 3, 8)
ax5.set_title(r'$\bf{(e)}$'+' SSTA, Lead=15 month', loc='left')
m5 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m5.fillcontinents(color='0.9')
m5.drawcoastlines(linewidth=0.45, color='black')
a5 = plt.contourf(LON, LAT, thetao_15, norm=thetao_norm, cmap=cmap, levels=levels)
ax5.add_patch(plt.Rectangle((120, -30), 150, 60, color="red", fill=False, linewidth=1, linestyle='dashed'))
ax5.set_yticks(np.arange(-60, 61, 30))
ax5.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax5.set_xticks(np.arange(0, 361, 30))
ax5.set_xticklabels(['0$^{\circ}$', '30$^{\circ}$E', '60$^{\circ}$E', '90$^{\circ}$E', '120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$',
                     '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W','60$^{\circ}$W', '30$^{\circ}$W','0$^{\circ}$'])

ax6 = plt.subplot(4, 3, 9)
ax6.set_title(r'$\bf{(f)}$'+' SSTA, Lead=18 month', loc='left')
m6 = Basemap(projection='cyl', llcrnrlon=0, llcrnrlat=-60, urcrnrlon=360, urcrnrlat=60, resolution='l', lon_0=180, lat_0=0)
m6.fillcontinents(color='0.9')
m6.drawcoastlines(linewidth=0.45, color='black')
a6 = plt.contourf(LON, LAT, thetao_18, norm=thetao_norm, cmap=cmap, levels=levels)
ax6.add_patch(plt.Rectangle((120, -30), 150, 60, color="red", fill=False, linewidth=1, linestyle='dashed'))
ax6.set_yticks(np.arange(-60, 61, 30))
ax6.set_yticklabels(['60$^{\circ}$S', '30$^{\circ}$S', '0$^{\circ}$', '30$^{\circ}$N', '60$^{\circ}$N'])
ax6.set_xticks(np.arange(0, 361, 30))
ax6.set_xticklabels(['0$^{\circ}$', '30$^{\circ}$E', '60$^{\circ}$E', '90$^{\circ}$E', '120$^{\circ}$E', '150$^{\circ}$E', '180$^{\circ}$',
                     '150$^{\circ}$W', '120$^{\circ}$W', '90$^{\circ}$W','60$^{\circ}$W', '30$^{\circ}$W','0$^{\circ}$'])

ax7 = plt.subplot(4, 3, 4)
m7 = Basemap(projection='cyl', llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=180, lat_0=0)
m7.fillcontinents(color='0.9')
m7.drawcoastlines(linewidth=0.45, color='black')
a7 = plt.contourf(LON, LAT, thetao_3, norm=thetao_norm, cmap=cmap, levels=levels)
ax7.set_yticks(np.arange(-30, 31, 15))
ax7.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax7.set_xticks(np.arange(120, 271, 15))
ax7.set_xticklabels(['120$^{\circ}$', '135$^{\circ}$E', '150$^{\circ}$E', '165$^{\circ}$E', '180$^{\circ}$',
                     '165$^{\circ}$W', '150$^{\circ}$W', '135$^{\circ}$W', '120$^{\circ}$W', '105$^{\circ}$W', '90$^{\circ}$W'])
ax7.arrow(170, 0, 20, 0, width=0.5, head_width=2.0, color='k')
ax7.arrow(170, -5, 20, 0, width=0.5, head_width=2.0, color='k')
ax7.arrow(170, -10, 20, 0, width=0.5, head_width=2.0, color='k')
ax7.arrow(170, 5, 20, 0, width=0.5, head_width=2.0, color='k')

ax8 = plt.subplot(4, 3, 5)
m8 = Basemap(projection='cyl', llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=180, lat_0=0)
m8.fillcontinents(color='0.9')
m8.drawcoastlines(linewidth=0.45, color='black')
a8 = plt.contourf(LON, LAT, thetao_6, norm=thetao_norm, cmap=cmap, levels=levels)
ax8.set_yticks(np.arange(-30, 31, 15))
ax8.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax8.set_xticks(np.arange(120, 271, 15))
ax8.set_xticklabels(['120$^{\circ}$', '135$^{\circ}$E', '150$^{\circ}$E', '165$^{\circ}$E', '180$^{\circ}$',
                     '165$^{\circ}$W', '150$^{\circ}$W', '135$^{\circ}$W', '120$^{\circ}$W', '105$^{\circ}$W', '90$^{\circ}$W'])
ax8.arrow(185, 0, 20, 0, width=0.5, head_width=2.0, color='k')
ax8.arrow(185, -5, 20, 0, width=0.5, head_width=2.0, color='k')
ax8.arrow(185, 5, 20, 0, width=0.5, head_width=2.0, color='k')

ax9 = plt.subplot(4, 3, 6)
m9 = Basemap(projection='cyl', llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=180, lat_0=0)
m9.fillcontinents(color='0.9')
m9.drawcoastlines(linewidth=0.45, color='black')
a9 = plt.contourf(LON, LAT, thetao_9, norm=thetao_norm, cmap=cmap, levels=levels)
ax9.set_yticks(np.arange(-30, 31, 15))
ax9.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax9.set_xticks(np.arange(120, 271, 15))
ax9.set_xticklabels(['120$^{\circ}$', '135$^{\circ}$E', '150$^{\circ}$E', '165$^{\circ}$E', '180$^{\circ}$',
                     '165$^{\circ}$W', '150$^{\circ}$W', '135$^{\circ}$W', '120$^{\circ}$W', '105$^{\circ}$W', '90$^{\circ}$W'])
ax9.arrow(230, 0, 20, 0, width=0.5, head_width=2.0, color='k')
ax9.arrow(230, -5, 20, 0, width=0.5, head_width=2.0, color='k')
ax9.arrow(230, 5, 20, 0, width=0.5, head_width=2.0, color='k')

ax10 = plt.subplot(4, 3, 10)
m10 = Basemap(projection='cyl', llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=180, lat_0=0)
m10.fillcontinents(color='0.9')
m10.drawcoastlines(linewidth=0.45, color='black')
a10 = plt.contourf(LON, LAT, thetao_12, norm=thetao_norm, cmap=cmap, levels=levels)
ax10.set_yticks(np.arange(-30, 31, 15))
ax10.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax10.set_xticks(np.arange(120, 271, 15))
ax10.set_xticklabels(['120$^{\circ}$', '135$^{\circ}$E', '150$^{\circ}$E', '165$^{\circ}$E', '180$^{\circ}$',
                     '165$^{\circ}$W', '150$^{\circ}$W', '135$^{\circ}$W', '120$^{\circ}$W', '105$^{\circ}$W', '90$^{\circ}$W'])
ax10.arrow(215, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax10.arrow(220, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax10.arrow(225, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax10.arrow(230, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax10.arrow(235, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax10.arrow(240, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax10.arrow(255, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax10.arrow(260, 0, 0, 10, width=0.5, head_width=2.0, color='k')
ax10.arrow(265, 0, 0, 10, width=0.5, head_width=2.0, color='k')

ax11 = plt.subplot(4, 3, 11)
m11 = Basemap(projection='cyl', llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=180, lat_0=0)
m11.fillcontinents(color='0.9')
m11.drawcoastlines(linewidth=0.45, color='black')
a11 = plt.contourf(LON, LAT, thetao_15, norm=thetao_norm, cmap=cmap, levels=levels)
ax11.set_yticks(np.arange(-30, 31, 15))
ax11.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax11.set_xticks(np.arange(120, 271, 15))
ax11.set_xticklabels(['120$^{\circ}$', '135$^{\circ}$E', '150$^{\circ}$E', '165$^{\circ}$E', '180$^{\circ}$',
                     '165$^{\circ}$W', '150$^{\circ}$W', '135$^{\circ}$W', '120$^{\circ}$W', '105$^{\circ}$W', '90$^{\circ}$W'])
ax11.arrow(230, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax11.arrow(235, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax11.arrow(240, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax11.arrow(245, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax11.arrow(250, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax11.arrow(255, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax11.arrow(260, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax11.arrow(265, 5, 0, 10, width=0.5, head_width=2.0, color='k')
ax11.arrow(210, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax11.arrow(215, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax11.arrow(220, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax11.arrow(225, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax11.arrow(230, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax11.arrow(235, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax11.arrow(240, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax11.arrow(245, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax11.arrow(250, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax11.arrow(255, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax11.arrow(260, 0, 0, -10, width=0.5, head_width=2.0, color='k')
ax11.arrow(265, 0, 0, -10, width=0.5, head_width=2.0, color='k')

ax12 = plt.subplot(4, 3, 12)
m12 = Basemap(projection='cyl', llcrnrlon=120, llcrnrlat=-30, urcrnrlon=270, urcrnrlat=30, resolution='l', lon_0=180, lat_0=0)
m12.fillcontinents(color='0.9')
m12.drawcoastlines(linewidth=0.45, color='black')
a12 = plt.contourf(LON, LAT, thetao_18, norm=thetao_norm, cmap=cmap, levels=levels)
ax12.set_yticks(np.arange(-30, 31, 15))
ax12.set_yticklabels(['30$^{\circ}$S', '15$^{\circ}$S', '0$^{\circ}$', '15$^{\circ}$N', '30$^{\circ}$N'])
ax12.set_xticks(np.arange(120, 271, 15))
ax12.set_xticklabels(['120$^{\circ}$', '135$^{\circ}$E', '150$^{\circ}$E', '165$^{\circ}$E', '180$^{\circ}$',
                     '165$^{\circ}$W', '150$^{\circ}$W', '135$^{\circ}$W', '120$^{\circ}$W', '105$^{\circ}$W', '90$^{\circ}$W'])
ax12.arrow(220, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax12.arrow(225, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax12.arrow(230, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax12.arrow(235, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax12.arrow(240, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax12.arrow(245, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax12.arrow(250, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax12.arrow(255, 10, 0, 10, width=0.5, head_width=2.0, color='k')
ax12.arrow(205, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax12.arrow(210, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax12.arrow(215, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax12.arrow(220, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax12.arrow(225, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax12.arrow(230, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax12.arrow(235, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax12.arrow(240, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax12.arrow(245, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax12.arrow(250, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax12.arrow(255, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax12.arrow(260, -5, 0, -10, width=0.5, head_width=2.0, color='k')
ax12.arrow(265, -5, 0, -10, width=0.5, head_width=2.0, color='k')

plt.tight_layout()
plt.subplots_adjust(left=None, bottom=None, right=None, top=None, wspace=0.15, hspace=0.3)
cb = fig.colorbar(a1, ax=[ax1, ax2, ax3, ax4, ax5, ax6, ax7, ax8, ax9, ax10, ax11, ax12],
                  orientation='vertical', shrink=0.47, pad=0.02)
tick_locator = ticker.MaxNLocator(nbins=7)
cb.locator = tick_locator
cb.set_ticks(np.linspace(-5, 6, 12))
cb.set_ticklabels(np.linspace(-5, 6, 12))
cb.update_ticks()
plt.savefig("./ENSO_dynamics_obs.pdf", dpi=500, bbox_inches='tight')
plt.show()
