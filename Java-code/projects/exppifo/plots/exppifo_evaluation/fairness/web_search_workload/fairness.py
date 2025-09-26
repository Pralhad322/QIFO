# -*- coding: utf-8 -*-
"""
@author: H. Mostafaei
"""

import matplotlib
import os,  re
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from utils import *
import matplotlib.font_manager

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
file = "projects/exppifo/plots/exppifo_evaluation/fairness/web_search_workload/fairness_sppifo_fct_queue_effect.dat"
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

# fig, axes = plt.subplots(nrows=1, ncols=1)
xlabeles=[0.2,0.4,0.6,0.8]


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



