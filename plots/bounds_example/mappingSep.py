import numpy as np
import matplotlib.pyplot as plt
from utils import *
import re
import math

def load_data(filename, rank_only=True):
    data = []
    with open(filename, 'r') as f:
        for line in f:
            if not rank_only or 'rank:' in line:
                l = re.findall(r"[\d]+", line)
                if int(l[0])>0:
                    data.append(int(l[0]))
    return data

def plot_cdf(data, title, filename, bounds):
    x_sorted = np.sort(data)
    y = np.arange(len(x_sorted)) / (len(x_sorted) - 1)
    set_paper_rcs_powerBounds()

        
    fig, ax = plt.subplots()
    ax.plot(x_sorted, y, color='purple', linestyle='-', lw=1.5)

    ax.set_title(title)
    ax.set_xlabel('Ranks')
    ax.set_ylabel('CDF')

    # X-axis: log scale and dynamic ticks
    max_val = max(x_sorted)
    max_pow = math.ceil(np.log2(max_val))
    min_pow = 0  # Force start from 2^0
    tick_powers = np.arange(min_pow, max_pow + 4,4)
    tick_vals = [2**p for p in tick_powers]

    ax.set_xscale('log', base=2)
    ax.set_xticks(tick_vals)
    ax.set_xticklabels([f"$2^{{{p}}}$" for p in tick_powers])
    ax.set_xlim(2**min_pow, 2**max_pow)


    ax.set_yticks(np.arange(0, 1.2, 0.2))
    ax.set_ylim(0, 1.05)
    ax.grid(color='black', linestyle='--', dashes=(5, 15), lw=0.2, alpha=0.8)

    # Shade and label quantile regions
    x_min = 2 ** 0
    x_max = 2 ** tick_powers[-1]

    for (start_exp, end_exp, color, alpha), label in zip(bounds, ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6"]):
        start_val = 2 ** start_exp
        end_val = 2 ** end_exp

        # Skip region completely outside view
        if end_val < x_min or start_val > x_max:
            continue

        # Clip region if partially visible
        span_start = max(start_val, x_min)
        span_end = min(end_val, x_max)

        # Draw shaded area
        ax.axvspan(span_start, span_end, color=color, alpha=alpha)

        # Compute label position: exact center of original bounds, shifted slightly left (85%)
        label_val = 2 ** ((start_exp + end_exp) / 2)
        if x_min <= label_val <= x_max:
            ax.text(label_val * 0.9, 0.5, f'{label}', ha='center', va='center', fontsize=11,style='italic')

    fig.tight_layout()
    plt.savefig(filename, format="pdf", bbox_inches='tight', pad_inches=0.05)
    plt.close()

def plot_cdf_DM(data, title, filename, bounds):
    x_sorted = np.sort(data)
    y = np.arange(len(x_sorted)) / (len(x_sorted) - 1)
    set_paper_rcs_powerBounds()

    fig, ax = plt.subplots()
    ax.plot(x_sorted, y, color='purple', linestyle='-', lw=1.5)

    ax.set_title(title)
    ax.set_xlabel('Ranks')
    ax.set_ylabel('CDF')

    # X-axis: log scale and dynamic ticks
    max_val = max(x_sorted)
    max_pow = math.ceil(np.log2(max_val))+1
    min_pow = 0  # Force start from 2^0
    tick_powers = np.arange(min_pow, max_pow + 5,4)
    tick_vals = [2**p for p in tick_powers]

    ax.set_xscale('log', base=2)
    ax.set_xticks(tick_vals)
    ax.set_xticklabels([f"$2^{{{p}}}$" for p in tick_powers])
    ax.set_xlim(2**min_pow, 2**max_pow)

    ax.set_yticks(np.arange(0, 1.2, 0.2))
    ax.set_ylim(0, 1.0)
    ax.grid(color='black', linestyle='--', dashes=(5, 15), lw=0.2, alpha=0.8)

    # Shade and label quantile regions
    x_min = 2 ** 0
    x_max = 2 ** 27

    for (start_exp, end_exp, color, alpha), label in zip(bounds, ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6"]):
        start_val = 2 ** start_exp
        end_val = 2 ** end_exp

        # Skip region completely outside view
        if end_val < x_min or start_val > x_max:
            continue

        # Clip region if partially visible
        span_start = max(start_val, x_min)
        span_end = min(end_val, x_max)

        # Draw shaded area
        ax.axvspan(span_start, span_end, color=color, alpha=alpha)

        # Label placement logic:
        label_val = 2 ** ((start_exp + end_exp) / 2)

        # Check if label is within x-axis range
        if x_min <= label_val <= x_max:
            # For `Q1` especially, shift it left (85% of the width of the region)
            if label == "Q1":
                label_val *= 0.85  # Shift slightly left for better placement

            ax.text(label_val, 0.5, f'{label}', ha='center', va='center', style='italic')

    fig.tight_layout()
    plt.savefig(filename, format="pdf", bbox_inches='tight', pad_inches=0.05)
    plt.close()

# Load data
WSx = load_data("console-50-WS-10s-Zeros.txt", rank_only=True)
DMx = load_data("console-50-DM-10s-Zeros.txt", rank_only=True)
HDx = load_data("console-50-HD-10s-Zeros.txt", rank_only=True)
#WSx = WSx[len(WSx)//2:]
#DMx = DMx[len(DMx)//2:]
#print('MaxWS:', np.max(WSx))
#print('MaxDM:', np.max(DMx))
print('MaxHD:', np.max(HDx))

# Q-region bounds (log2 start, log2 end, color, alpha)
bounds = [
    (0, 10, 'green', 0.3),
    (10, 13, 'green', 0.1),
    (13, 16, 'red', 0.1),
    (16, 19, 'red', 0.2),
    (19, 22, 'red', 0.3),
    (22, 25, 'red', 0.4)
]

boundsDM = [
    (0, 10.5, 'green', 0.3),
    (10.5, 13.8, 'green', 0.1),
    (13.8, 17.1, 'red', 0.1),
    (17.1, 20.4, 'red', 0.2),
    (20.4, 23.7, 'red', 0.3),
    (23.7, 27, 'red', 0.4)
]
# Plot each
plot_cdf(WSx, 'Websearch', 'websearch_cdf.pdf', bounds)
plot_cdf_DM(DMx, 'Datamining', 'datamining_cdf.pdf', boundsDM)
plot_cdf_DM(HDx, 'Hadoop', 'hadoop_cdf.pdf', boundsDM)


