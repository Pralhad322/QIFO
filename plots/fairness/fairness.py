# -*- coding: utf-8 -*-
"""
Created on Wed Jun  8 13:23:53 2022

@author: inet
"""


# importing package
import matplotlib

import os,  re
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from utils import *
import matplotlib.font_manager
#----------------------------------Large--------------------

width = 0.2
           


PIFO_ws=[]
SPPIFO8_ws=[]
SPPIFO16_ws=[]
SPPIFO24_ws=[]
SPPIFO32_ws=[]
RARA8_ws=[]
RARA16_ws=[]
RARA24_ws=[]
RARA32_ws=[]

hatches = ['////', 'xxxx', '\\\\\\\\', '----', '++++', 'oooo', '....', '**', '|||']


set_paper_rcs_fairness()
file = "fairness_sppifo_fct_queue_effect.dat"
r = open(file, 'r')
lines = r.readlines()[1:]
for i, line in enumerate(lines):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    print(l)
    if len(l)>1:
        PIFO_ws.append(float(l[1]))
        SPPIFO8_ws.append(float(l[2]))
        SPPIFO16_ws.append(float(l[3]))
        SPPIFO24_ws.append(float(l[4]))
        SPPIFO32_ws.append(float(l[5]))
        RARA8_ws.append(float(l[6]))
        RARA16_ws.append(float(l[7])) 
        RARA24_ws.append(float(l[8])) 
        RARA32_ws.append(float(l[9]))    
#----------------------------Time Large-----------------------------------------

# fig, axes = plt.subplots(nrows=1, ncols=1)
xlabeles=[0.2,0.4,0.6,0.8]
# x = np.arange(len(RARA8_ws))
# # plot data in grouped manner of bar type
# plt.bar(x-0.2, RARA8_ws, width, label='RARA', color=DCMcolor,hatch="////")
# plt.bar(x-0.2, RARA16_ws, width, label='RARA', color=DCMcolor,hatch="////")
# plt.bar(x-0.2, RARA24_ws, width, label='RARA', color=DCMcolor,hatch="////")
# plt.bar(x-0.2, RARA32_ws, width, label='RARA', color=DCMcolor,hatch="////")
# plt.bar(x, SPPIFO8_ws, width, label='SP-PIFO', color=ECMcolor,hatch="xxxx")
# plt.bar(x+0.2, PIFO_ws, width, label='PIFO', color=Defaultcolor,hatch="++++")
# plt.rcParams['hatch.linewidth'] = 0.15
# for ax in fig.get_axes():

#     ax.set_xticks(range(0,len(RARA8_ws),1))
#     ax.set_xticklabels(xlabeles)
#     ax.set_yticks(np.arange(0,70,10))
#     ax.set_ylim(0,60)
#     ax.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=1)
#     ax.label_outer()
# plt.xlabel('Load')
# plt.ylabel('Flow completion time [ms]')
# # leg=plt.legend(bbox_to_anchor=(1.02505, 1.160),loc="best",numpoints=1, frameon=True, ncol=3, columnspacing=1.0, handletextpad=1,facecolor="lightgrey", labelspacing=4)
# leg=plt.legend(loc="best",numpoints=1, frameon=True, ncol=1, columnspacing=1.0, handletextpad=1)
# leg.get_frame().set_edgecolor('black')
# leg.get_frame().set_linewidth(0.10)

# name='fairness-fct'
# plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
# plt.close()

# def bar_plot(ax, data, colors=None, total_width=0.8, single_width=1, legend=True):
#     """Draws a bar plot with multiple bars per data point.
# 
#     Parameters
#     ----------
#     ax : matplotlib.pyplot.axis
#         The axis we want to draw our plot on.
# 
#     data: dictionary
#         A dictionary containing the data we want to plot. Keys are the names of the
#         data, the items is a list of the values.
# 
#         Example:
#         data = {
#             "x":[1,2,3],
#             "y":[1,2,3],
#             "z":[1,2,3],
#         }
# 
#     colors : array-like, optional
#         A list of colors which are used for the bars. If None, the colors
#         will be the standard matplotlib color cyle. (default: None)
# 
#     total_width : float, optional, default: 0.8
#         The width of a bar group. 0.8 means that 80% of the x-axis is covered
#         by bars and 20% will be spaces between the bars.
# 
#     single_width: float, optional, default: 1
#         The relative width of a single bar within a group. 1 means the bars
#         will touch eachother within a group, values less than 1 will make
#         these bars thinner.
# 
#     legend: bool, optional, default: True
#         If this is set to true, a legend will be added to the axis.
#     """
# 
#     # Check if colors where provided, otherwhise use the default color cycle
#     if colors is None:
#         # Use default if not provided
#         colors = [
#             "#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd",
#             "#8c564b", "#e377c2", "#7f7f7f", "#bcbd22"
#         ]
#         # colors = plt.rcParams['axes.prop_cycle'].by_key()['color']
# 
#     # Number of bars per group
#     n_bars = len(data)
# 
#     # The width of a single bar
#     bar_width = total_width / n_bars
# 
#     # List containing handles for the drawn bars, used for the legend
#     bars = []
# 
#     # Iterate over all data
#     for i, (name, values) in enumerate(data.items()):
#         # The offset in x direction of that bar
#         x_offset = (i - n_bars / 2) * bar_width + bar_width / 2
# 
#         # Draw a bar for every value of that type
#         for x, y in enumerate(values):
#             bar = ax.bar(x + x_offset, y, width=bar_width * single_width, color=colors[i])
#             print(f"Drawing {name} with color {colors[i]}")
# 
#         # Add a handle to the last drawn bar, which we'll need for the legend
#         bars.append(bar[0])
# 
#     # Draw legend if we need
#     if legend:
#         ax.legend(bars, data.keys(),ncol=3,fontsize=8.5)

def bar_plot(ax, data, colors=None, hatches=None, total_width=0.8, single_width=1, legend=True):
    if colors is None:
        # colors = plt.rcParams['axes.prop_cycle'].by_key()['color']
        colors = sns.color_palette("dark", n_colors=9)
    # if hatches is None:
    #     hatches = ['////', 'xxxx', '\\\\', '----', '++++', 'oooo', '....', '****', '||||']

    n_bars = len(data)
    bar_width = total_width / n_bars
    bars = []

    for i, (name, values) in enumerate(data.items()):
        x_offset = (i - n_bars / 2) * bar_width + bar_width / 2

        for x, y in enumerate(values):
            bar = ax.bar(
                x + x_offset, y,
                width=bar_width * single_width,
                color=colors[i % len(colors)]#,
                # hatch=hatches[i % len(hatches)]
            )
        bars.append(bar[0])

    if legend:
        ax.legend(bars, data.keys(), ncol=3, fontsize=8.5)

if __name__ == "__main__":
    # Usage example:
    data = {
        "Exp-PIFO8": RARA8_ws,
        "Exp-PIFO16": RARA16_ws,
        "Exp-PIFO24": RARA24_ws,
        "Exp-PIFO32": RARA32_ws,
        "PIFO": PIFO_ws,
        "SPPIFO8": SPPIFO8_ws,
        "SPPIFO16": SPPIFO16_ws,
        "SPPIFO24": SPPIFO24_ws,
        "SPPIFO32": SPPIFO32_ws,
    }

    fig, ax = plt.subplots()
    bar_plot(ax, data, total_width=.8, single_width=.9)
    for ax in fig.get_axes():
        ax.set_xticks(range(0,len(RARA8_ws),1))
        ax.set_xticklabels(xlabeles)
        ax.set_yticks(np.arange(0,70,10))
        ax.set_ylim(0,60)
        ax.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.7)
        ax.label_outer()
    plt.xlabel('Load')
    plt.ylabel('Flow completion time [ms]')
    name='fairness-fct'
    plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
    plt.close()



