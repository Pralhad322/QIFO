import matplotlib.pyplot as plt
import numpy as np
from utils import *
import pandas as pd

# Read the data from the text file
data = []
with open('pFabric_packet_drops_perQueue_DM_SPPIFO.dat', 'r') as file:
    for line in file:
        # Ignore lines starting with '#'
        if not line.startswith('#'):
            row = line.strip().split()
            row_values = [int(val) if val != '0' else 0 for val in row[1:]]
            data.append(row_values)
df = pd.DataFrame(data, columns=[ 'Q1', 'Q2', 'Q3', 'Q4','Q5','Q6','Q7','Q8'])

set_paper_BarExtended()
colors=['tab:olive','tab:brown','tab:purple','tab:orange','tab:brown','tab:green','tab:red','tab:blue']
hatches = ['+++ooo', '\\\\', '----', '....', '+++', '////', 'oooo', 'xxxx']


# Normalize values within each stack
df_normalized = df.div(df.sum(axis=1), axis=0)

# Set desired maximum bar height
max_bar_height = 100
# plot data in stack manner of bar type
bars = df_normalized.plot( kind='bar', stacked=True ,color=colors)

# Generate a new hatch pattern for each value in the stacked bar
for patch, hatch in zip(bars.containers, hatches):
    for bar in patch:
        bar.set_hatch(hatch)
        bar.set_edgecolor('white')

xlabels=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
bars.set_xticklabels(xlabels,rotation=0)
bars.set_xlabel('Load')
bars.set_ylabel('Normalized packet drops')
# bars.set_yscale('log',base=2)
# plt.legend(bbox_to_anchor=(1.02, 1.295),loc="best",numpoints=1, frameon=True, ncol=4, columnspacing=4.085, handletextpad=0.1)
plt.legend(loc='upper center',
           bbox_to_anchor=(0.5, 1.3),
           frameon=True,
           ncol=4,
           columnspacing=2.65,
           handletextpad=0.1,
           fontsize=8)
plt.ylim(0,1)
plt.tight_layout()
# bars.set_ylim(1,10**7)
bars.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.7)
name='packet_drops_perQueue_dm_SPPIFO'
plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()


#--------------- WS---------------
# Read the data from the text file
data = []
with open('pFabric_packet_drops_perQueue_WS_SPPIFO.dat', 'r') as file:
    for line in file:
        # Ignore lines starting with '#'
        if not line.startswith('#'):
            row = line.strip().split()
            row_values = [int(val) if val != '0' else 0 for val in row[1:]]
            data.append(row_values)

df = pd.DataFrame(data, columns=[ 'Q1', 'Q2', 'Q3', 'Q4','Q5','Q6','Q7','Q8'])

# Normalize values within each stack
df_normalized = df.div(df.sum(axis=1), axis=0)

# Set desired maximum bar height
max_bar_height = 100
# plot data in stack manner of bar type
bars = df_normalized.plot( kind='bar', stacked=True ,color=colors)

# bars = df.plot( kind='bar', stacked=True ,color=colors)

# Generate a new hatch pattern for each value in the stacked bar
for patch, hatch in zip(bars.containers, hatches):
    for bar in patch:
        bar.set_hatch(hatch)
        bar.set_edgecolor('white')

xlabels=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
bars.set_xticklabels(xlabels,rotation=0)
bars.set_xlabel('Load')
bars.set_ylabel('Normalized packet drops')
# bars.set_yscale('log')
# plt.legend(bbox_to_anchor=(1.02, 1.295),loc="best",numpoints=1, frameon=True, ncol=4, columnspacing=4.085, handletextpad=0.1)
# bars.set_ylim(1,10**7)
plt.legend(loc='upper center',
           bbox_to_anchor=(0.5, 1.3),
           frameon=True,
           ncol=4,
           columnspacing=2.65,
           handletextpad=0.1,
           fontsize=8)
plt.ylim(0,1)
plt.tight_layout()
bars.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.7)
name='packet_drops_perQueue_ws_SPPIFO'
plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()