import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator
from utils import *



WS_y=[0.15,0.2,0.3,0.4,0.53,0.6,0.7,0.8,0.9,0.97,1]
WS_x=[10000,20000,30000,50000,80000,200000,1000000,2000000,5000000,10000000,30000000]
DM_y=[.1,.2,.3,.4,.5,.6,.7,.8,.9,.95,.98,1]
DM_x=[180,216,560,900,1100,1870,3160,10000,400000,3160000,100000000,1000000000]
HD_y=[0,0.01728594,0.022426176,0.027658305,0.06,0.104879491,0.335908276,0.515476971,0.641894623,0.772500294,0.889446481,0.957208265,0.965639401,0.9687178,0.974237092,0.983862831,1]
HD_x=[325,1177,4264,15443,28000,37323,51067,74908,93293,141819,237853,573344,2076744,7521945,27244995,98686787,223092956]

set_paper_rcs_powerBounds()
fig, ax  = plt.subplots()
ax.plot(WS_x,WS_y,label='WebSearch', color='tab:red',linestyle='-', lw=1.5,ms=5,marker='o', mfc='none')
plt.xscale('log', base=2)
ax.plot(DM_x,DM_y,label='DataMining', color='tab:green',linestyle='-', lw=1.5,ms=5,marker='s', mfc='none')
ax.plot(HD_x,HD_y,label='Haddop', color='tab:blue',linestyle='-', lw=1.5,ms=5,marker='d', mfc='none')
ax.set_title("Flow size distribution")
plt.legend(loc="best",numpoints=1, frameon=True, ncol=1, columnspacing=0.5, handletextpad=0.1)

fig.text(0.5, 0.04, 'Flow size [Bytes]', ha='center')
fig.text(0.0, 0.5, 'CDF', va='center', rotation='vertical')

 
ax.set_xscale('log', base=2)
ax.set_xlim(2**6,2**29) 
ax.set_xticks([2**p for p in range(13, 32,2)], labels=[2**p for p in range(13, 32,2)],rotation=45)

yticks=[0.0,0.2,0.4,0.6,0.8,1.0]
for ax in fig.get_axes():
    ax.set_xscale('log', base=2)
    ax.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.8)
    ax.set_yticks(np.arange(0,1.2,.2))
    ax.set_ylim(0,1.05)
    ax.set_yticklabels(yticks)


plt.xscale('log', base=2)
fig.tight_layout() 
plt.savefig("flow_CDF.pdf",format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()