# -*- coding: utf-8 -*-
"""
Created on Wed Jun  8 13:23:53 2022

@author: inet
"""


# importing package
import matplotlib

import os,  re

import matplotlib.pyplot as plt

import numpy as np
from utils import *
import matplotlib.font_manager
from matplotlib.ticker import FormatStrFormatter

smallColor='black'
ECMcolor='darkslateblue'
DCMcolor='chocolate'
Defaultcolor='tab:cyan'
#----------------------------------Large--------------------

width = 0.4
colors=['tab:blue','tab:red','tab:green']
hatches = [ 'xxxx', '\\\\', '////']
           
smallColor='black'
ECMcolor='darkslateblue'
DCMcolor='chocolate'

PIFO_ws=[]
ExpPIFO_ws=[]
SPPIFO_ws=[]

PIFO_dm=[]
ExpPIFO_dm=[]
SPPIFO_dm=[]

set_paper_Bar()
file = "pFabric_packet_drops_WS.dat"
r = open(file, 'r')
lines = r.readlines()[1:]
for i, line in enumerate(lines):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        PIFO_ws.append(int(l[3]))
        SPPIFO_ws.append(int(l[4]))    
        ExpPIFO_ws.append(int(l[5]))

file = "pFabric_packet_drops_DM.dat"
r = open(file, 'r')
lines = r.readlines()[1:]
for i, line in enumerate(lines):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    # print(l)
    if len(l)>1:
        PIFO_dm.append(int(l[3]))
        SPPIFO_dm.append(int(l[4]))   
        ExpPIFO_dm.append(int(l[5]))
#----------------------------Time Large-----------------------------------------

# fig, axes = plt.subplots(nrows=1, ncols=1)
xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]

def bar_plot(ax, data, colors=None, total_width=0.8, single_width=1, legend=True):
    """Draws a bar plot with multiple bars per data point.

    Parameters
    ----------
    ax : matplotlib.pyplot.axis
        The axis we want to draw our plot on.

    data: dictionary
        A dictionary containing the data we want to plot. Keys are the names of the
        data, the items is a list of the values.

        Example:
        data = {
            "x":[1,2,3],
            "y":[1,2,3],
            "z":[1,2,3],
        }

    colors : array-like, optional
        A list of colors which are used for the bars. If None, the colors
        will be the standard matplotlib color cyle. (default: None)

    total_width : int, optional, default: 0.8
        The width of a bar group. 0.8 means that 80% of the x-axis is covered
        by bars and 20% will be spaces between the bars.

    single_width: int, optional, default: 1
        The relative width of a single bar within a group. 1 means the bars
        will touch eachother within a group, values less than 1 will make
        these bars thinner.

    legend: bool, optional, default: True
        If this is set to true, a legend will be added to the axis.
    """

    # Check if colors where provided, otherwhise use the default color cycle
    if colors is None:
        colors = plt.rcParams['axes.prop_cycle'].by_key()['color']

    # Number of bars per group
    n_bars = len(data)

    # The width of a single bar
    bar_width = total_width / n_bars

    # List containing handles for the drawn bars, used for the legend
    bars = []

    # Iterate over all data
    for i, (name, values) in enumerate(data.items()):
        # The offset in x direction of that bar
        x_offset = (i - n_bars / 2) * bar_width + bar_width / 2

        # Draw a bar for every value of that type
        for x, y in enumerate(values):
            bar = ax.bar(x + x_offset, y, width=bar_width * single_width, color=colors[i % len(colors)],hatch=hatches[i % len(hatches)],edgecolor='white')

        # Add a handle to the last drawn bar, which we'll need for the legend
        bars.append(bar[0])

    # Draw legend if we need
    if legend:
        ax.legend(bars, data.keys(),ncol=3,loc='upper center', bbox_to_anchor=(0.5, 1.165),columnspacing=4.5, fontsize=9)


if __name__ == "__main__":
    # Usage example:
    data = {
        "Exp-PIFO": ExpPIFO_ws,
        "PIFO": PIFO_ws,
        "SPPIFO": SPPIFO_ws,
    }

    fig, ax = plt.subplots()
    bar_plot(ax, data, total_width=.8, single_width=.9)
    for ax in fig.get_axes():
        ax.set_xticks(range(0,len(ExpPIFO_ws),1))
        ax.set_xticklabels(xlabeles)
        ax.set_yscale('log',base=10)
        ax.set_ylim(1,10**7)
        # ax.set_yticks(range(1,10**7))
        # ax.set_yticks(np.arange(1,2**22,2**15))
        ax.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.7)
        ax.yaxis.set_minor_formatter(FormatStrFormatter("%.1f"))
        ax.label_outer()
    plt.xlabel('Load')
    plt.ylabel('Packet drops')
    name='packet_drops_ws'
    plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
    plt.close()

    # Usage example:
    data_dm = {
        "Exp-PIFO": ExpPIFO_dm,
        "PIFO": PIFO_dm,
        "SPPIFO": SPPIFO_dm,
    }


    fig_dm, ax_dm = plt.subplots()
    # print(data)
    bar_plot(ax_dm, data_dm, total_width=.8, single_width=.9)
    for ax in fig_dm.get_axes():
        ax.set_xticks(range(0,len(ExpPIFO_dm),1))
        ax.set_xticklabels(xlabeles)
        # ax.set_yticks(np.arange(0,70,10))
        ax.set_yscale('log',base=10)
        ax.set_ylim(1,10**7)
        # ax.set_ylim(1,2**23)
        ax.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.7)
        ax.label_outer()
    plt.xlabel('Load')
    plt.ylabel('Packet drops')
    name='packet_drops_dm'
    plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
    plt.close()



