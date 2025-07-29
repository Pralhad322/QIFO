package ch.ethz.systems.netbench.xpt.ports.EXPPIFO;


import ch.ethz.systems.netbench.core.log.SimulationLogger;
import ch.ethz.systems.netbench.core.network.NetworkDevice;
import ch.ethz.systems.netbench.core.network.Packet;
import ch.ethz.systems.netbench.xpt.tcpbase.FullExtTcpPacket;
import ch.ethz.systems.netbench.xpt.tcpbase.PriorityHeader;

import java.util.*;
import java.util.concurrent.ArrayBlockingQueue;
import java.util.ArrayList;
import java.util.Map;


public class EXPPIFOQueue implements Queue {
    public static int MR;
    public static int counter;
    public static int iterCnt;
    public static int NQ;
    public static int rank;
    public static int HP;
    public static int number;


    private final ArrayList<ArrayBlockingQueue> queueList;
    private Map queueBounds;
    private int ownId;
    private String stepSize;
    long trackLenght;
    public EXPPIFOQueue(long numQueues, long perQueueCapacity, NetworkDevice ownNetworkDevice, String stepSize, long windowSize){

        trackLenght=windowSize;

        this.queueList = new ArrayList((int)numQueues);
        this.queueBounds = new HashMap();

        ArrayBlockingQueue fifo;
        for (int i = 0; i < (int) numQueues; i++) {
            fifo = new ArrayBlockingQueue<Packet>((int) perQueueCapacity);
            queueList.add(fifo);
            queueBounds.put(i,0);
            //NQ = (int)numQueues;
        }
        this.ownId = ownNetworkDevice.getIdentifier();
        this.stepSize = stepSize;
        MR=Integer.MIN_VALUE;

    }

    // Packet dropped and null returned if selected queue exceeds its size
    @Override
    public boolean offer(Object o) {

        // Extract rank from header
        Packet packet = (Packet) o;
        PriorityHeader header = (PriorityHeader) packet;
        int rank = (int) header.getPriority();
        rank = (int) Math.max(0, (header.getPriority() - 64));

        NQ = queueList.size();
        long pktSize = packet.getSizeBit();
        counter += 1;
//        if (pktSize > 1) {
//            System.out.println("rank: " + rank );
//        }
        if (counter == trackLenght) {
            MR = rank;
            counter = 0;
        }

        // when using Max as the pivot rank
        int steps = 0;
        if (rank > MR) {   //if we receive a rank greater than max_rank, max_rank is changed
            MR = rank;
            HP = (int) Math.ceil(Math.log(MR) / Math.log(2));  //find the highest power of 2
            double gamma = Math.log(1500) / Math.log(2);
            for (int k = 0; k < NQ; k++) {
                double a = (double) ((HP - gamma) * k / (NQ - 1));
                double exponent = (double) (a + gamma);
                int bound = (int) Math.pow(2, exponent);
                queueBounds.put(k, bound);
                SimulationLogger.increaseStatisticCounter("BOUNDS_CHANGED");
            }

        } else {    // when max_rank does not change, bounds do not change

            HP = (int) Math.ceil(Math.log(MR) / Math.log(2));
            double gamma = Math.log(1500) / Math.log(2);
            for (int k = 0; k < NQ; k++) {
                double a = (double) ((HP - gamma) * k / (NQ - 1));
                double exponent = (double) (a + gamma);
                int bound = (int) Math.pow(2, exponent);
                queueBounds.put(k, bound);
                SimulationLogger.increaseStatisticCounter("BOUNDS_CHANGED");
            }
        }
        boolean returnValue = false;

        // Mapping based on queue bounds
        int currentQueueBound;
        for (int q = 0; q < queueList.size(); q++) {
            currentQueueBound = (int) queueBounds.get(q);

            if ((rank < currentQueueBound) || q == NQ) {
                boolean result = queueList.get(q).offer(o);
                if (!result) {
                    returnValue = false;
                    if (q == 0) {
                        SimulationLogger.increaseStatisticCounter("PACKETS_DROPPED_ZERO");
                    } else if (q == 1) {
                        SimulationLogger.increaseStatisticCounter("PACKETS_DROPPED_ONE");
                    } else if (q == 2) {
                        SimulationLogger.increaseStatisticCounter("PACKETS_DROPPED_TWO");
                    } else if (q == 3) {
                        SimulationLogger.increaseStatisticCounter("PACKETS_DROPPED_THREE");
                    } else if (q == 4) {
                        SimulationLogger.increaseStatisticCounter("PACKETS_DROPPED_FOUR");
                    } else if (q == 5) {
                        SimulationLogger.increaseStatisticCounter("PACKETS_DROPPED_FIVE");
                    } else if (q == 6) {
                        SimulationLogger.increaseStatisticCounter("PACKETS_DROPPED_SIX");
                    } else if (q == 7) {
                        SimulationLogger.increaseStatisticCounter("PACKETS_DROPPED_SEVEN");
                    }
                    break;
                } else {
                    returnValue = true;
                    break;
                }
            }
        }
        return returnValue;
    }

    @Override
    public Object poll() {
        Packet p;
        for (int q=0; q<queueList.size(); q++){
            p = (Packet) queueList.get(q).poll();
            if (p != null){

                PriorityHeader header = (PriorityHeader) p;
                int rank = (int)header.getPriority();
//                if(rank==0)
//                    System.out.println("rank: "+rank+" packetSize: "+header.getDataSizeByte()+ " FlowID: "+header.getFlowId());
//                else
//                    System.out.println("rank: "+rank+" packetSize: "+header.getDataSizeByte()+ " FlowID: "+header.getFlowId());


                // Log rank of packet enqueued and queue selected if enabled
                if(SimulationLogger.hasRankMappingEnabled()){
                    SimulationLogger.logRankMapping(this.ownId, rank, q);
                }

                if(SimulationLogger.hasQueueBoundTrackingEnabled()){
                    for (int c=queueList.size()-1; c>=0; c--){
                        SimulationLogger.logQueueBound(this.ownId, c, (int)queueBounds.get(c));
                    }
                }

                // Check whether there is an inversion: a packet with smaller rank in queue than the one polled
                if (SimulationLogger.hasInversionsTrackingEnabled()) {
                    int count_inversions = 0;
                    for (int i = 0; i <= queueList.size() - 1; i++) {
                        Object[] currentQueue = queueList.get(i).toArray();
                        for (int j = 0; j < currentQueue.length; j++) {
                            int r = (int) ((FullExtTcpPacket) currentQueue[j]).getPriority();
                            if (r < rank) {
                                count_inversions++;
                            }
                        }
                    }
                    if (count_inversions != 0) {
                        SimulationLogger.logInversionsPerRank(this.ownId, rank, count_inversions);
                    }
                }
                return p;
            }
        }
        return null;
    }

    @Override
    public int size() {
        int size = 0;
        for (int q=0; q<queueList.size(); q++){
            size += queueList.get(q).size();
        }
        return size;
    }

    @Override
    public boolean isEmpty() {
        boolean empty = true;
        for (int q=0; q<queueList.size(); q++){
            if(!queueList.get(q).isEmpty()){
                empty = false;
            }
        }
        return empty;
    }

    @Override
    public boolean contains(Object o) {
        return false;
    }

    @Override
    public Iterator iterator() {
        return null;
    }

    @Override
    public Object[] toArray() {
        return new Object[0];
    }

    @Override
    public Object[] toArray(Object[] objects) {
        return new Object[0];
    }

    @Override
    public boolean add(Object o) {
        return false;
    }

    @Override
    public boolean remove(Object o) {
        return false;
    }

    @Override
    public boolean addAll(Collection collection) {
        return false;
    }

    @Override
    public void clear() { }

    @Override
    public boolean retainAll(Collection collection) {
        return false;
    }

    @Override
    public boolean removeAll(Collection collection) {
        return false;
    }

    @Override
    public boolean containsAll(Collection collection) {
        return false;
    }

    @Override
    public Object remove() {
        return null;
    }

    @Override
    public Object element() {
        return null;
    }

    @Override
    public Object peek() {
        return null;
    }
}
