package ch.ethz.systems.netbench.xpt.ports.PIFO;

import ch.ethz.systems.netbench.core.Simulator;
import ch.ethz.systems.netbench.core.log.SimulationLogger;
import ch.ethz.systems.netbench.core.network.Link;
import ch.ethz.systems.netbench.core.network.NetworkDevice;
import ch.ethz.systems.netbench.core.network.OutputPort;
import ch.ethz.systems.netbench.core.network.Packet;
import ch.ethz.systems.netbench.core.network.PacketDispatchedEvent;
import ch.ethz.systems.netbench.ext.basic.IpHeader;
import ch.ethz.systems.netbench.xpt.tcpbase.FullExtTcpPacket;


public class PIFOOutputPort extends OutputPort {


    public PIFOOutputPort(NetworkDevice ownNetworkDevice, NetworkDevice targetNetworkDevice, Link link, long sizePackets) {
        super(ownNetworkDevice, targetNetworkDevice, link, new PIFOQueue(sizePackets, ownNetworkDevice));
    }

    /**
     * Enqueue the given packet.
     * There is no guarantee that the packet is actually sent,
     * as the queue buffer's limit might be reached. If the limit is reached,
     * the packet with lower priority (higher rank) is dropped.
     * @param packet    Packet instance
     */
    @Override
    public void enqueue(Packet packet) {

        if (!getIsSending()) {
            getLogger().logLinkUtilized(true);
            Simulator.registerEvent(new PacketDispatchedEvent(
                    (long)((double)packet.getSizeBit() / getLink().getBandwidthBitPerNs()),
                    packet,
                    this
            ));

            setIsSending();

        } else {

            PIFOQueue pq = (PIFOQueue) getQueue();
            FullExtTcpPacket droppedPacket = (FullExtTcpPacket)pq.offerPacket(packet);
            increaseBufferOccupiedBits(packet.getSizeBit());

            if (droppedPacket == null) {

                getLogger().logQueueState(pq.size(), getBufferOccupiedBits());

            } else {
                decreaseBufferOccupiedBits(droppedPacket.getSizeBit());
                getLogger().logQueueState(pq.size(), getBufferOccupiedBits());
                SimulationLogger.increaseStatisticCounter("PACKETS_DROPPED");

                // add logic to get packet drops based on flow size information
                long flowSize=0;
                flowSize=droppedPacket.getDataSizeByte();
                if(flowSize<100000)
                    SimulationLogger.increaseStatisticCounter("PACKETS_DROPPED_ZERO");
                else {
                    SimulationLogger.increaseStatisticCounter("PACKETS_DROPPED_ONE");
                }

                IpHeader ipHeader = (IpHeader) droppedPacket;
                if (ipHeader.getSourceId() == this.getOwnId()) {
                    SimulationLogger.increaseStatisticCounter("PACKETS_DROPPED_AT_SOURCE");
                }
            }
        }
    }


}
