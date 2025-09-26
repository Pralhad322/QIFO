package ch.ethz.systems.netbench.xpt.ports.QIFO;

import java.util.ArrayList;
import java.util.Collection;
import java.util.HashMap;
import java.util.Iterator;
import java.util.List;
import java.util.Map;
import java.util.NoSuchElementException;
import java.util.Queue;
import java.util.concurrent.ArrayBlockingQueue;

import ch.ethz.systems.netbench.core.log.SimulationLogger;
import ch.ethz.systems.netbench.core.network.NetworkDevice;
import ch.ethz.systems.netbench.core.network.Packet;
import ch.ethz.systems.netbench.xpt.tcpbase.FullExtTcpPacket;
import ch.ethz.systems.netbench.xpt.tcpbase.PriorityHeader;

public class QIFOQueue<E extends Packet> implements Queue<E> {

    private final ArrayList<ArrayBlockingQueue<Packet>> queueList;
    private final Map<Integer, Integer> queueBounds;
    private final KLLSketch scheduler;
    private final int ownId;
    private final List<Integer> currentQueueCapacity;

    public QIFOQueue(long numQueues, long perQueueCapacity, NetworkDevice ownNetworkDevice) {
        this.queueList = new ArrayList<>((int) numQueues);
        this.queueBounds = new HashMap<>();
        this.scheduler = new KLLSketch(256, .33);
        this.ownId = ownNetworkDevice.getIdentifier();
        this.currentQueueCapacity = new ArrayList<>((int) numQueues);
        for (int i = 0; i < (int) numQueues; i++) {
            queueList.add(new ArrayBlockingQueue<>((int) perQueueCapacity));
            queueBounds.put(i, 0);
            currentQueueCapacity.add(0);
        }
    }

    @Override
    public boolean add(E e) {
        return offer(e);
    }

    @Override
    public boolean offer(E e) {
        Packet packet = (Packet) e;
        PriorityHeader header = (PriorityHeader) packet;
        int rank = (int) header.getPriority();
        scheduler.insert(rank);
        int queueIdx = scheduler.getQueueIndex(rank);

        if (queueIdx == -1 || queueIdx == 8) {
            return false;
        }
        
        boolean result = queueList.get(queueIdx).offer(packet);
        if (result) {
            currentQueueCapacity.set(queueIdx, currentQueueCapacity.get(queueIdx) + 1);
        }
        return result;
    }

    @Override
    public E remove() {
        E element = poll();
        if (element == null) {
            throw new NoSuchElementException();
        }
        return element;
    }

    @SuppressWarnings("unchecked")
    @Override
    public E poll() {
        for (int q = 0; q < queueList.size(); q++) {
            Packet p = queueList.get(q).poll();
            if (p != null) {
                currentQueueCapacity.set(q, currentQueueCapacity.get(q) - 1);
                PriorityHeader header = (PriorityHeader) p;
                int rank = (int) header.getPriority();

                if (SimulationLogger.hasRankMappingEnabled()) {
                    SimulationLogger.logRankMapping(this.ownId, rank, q);
                }

                if (SimulationLogger.hasQueueBoundTrackingEnabled()) {
                    for (int c = queueList.size() - 1; c >= 0; c--) {
                        SimulationLogger.logQueueBound(this.ownId, c, queueBounds.get(c));
                    }
                }

                if (SimulationLogger.hasInversionsTrackingEnabled()) {
                    int countInversions = 0;
                    for (ArrayBlockingQueue<Packet> qList : queueList) {
                        for (Packet pkt : qList) {
                            int r = (int) ((FullExtTcpPacket) pkt).getPriority();
                            if (r < rank) {
                                countInversions++;
                            }
                        }
                    }
                    if (countInversions != 0) {
                        SimulationLogger.logInversionsPerRank(this.ownId, rank, countInversions);
                    }
                }

                return (E) p;
            }
        }
        return null;
    }

    @Override
    public E element() {
        E element = peek();
        if (element == null) {
            throw new NoSuchElementException();
        }
        return element;
    }

    @Override
    public E peek() {
        return null;
    }

    @Override
    public int size() {
        return queueList.stream().mapToInt(ArrayBlockingQueue::size).sum();
    }

    @Override
    public boolean isEmpty() {
        return queueList.stream().allMatch(ArrayBlockingQueue::isEmpty);
    }

    @Override
    public boolean contains(Object o) {
        // Implement contains logic
        return false;
    }

    @Override
    public Iterator<E> iterator() {
        // Implement iterator logic
        return null;
    }

    @Override
    public Object[] toArray() {
        // Implement toArray logic
        return new Object[0];
    }

    @Override
    public <T> T[] toArray(T[] a) {
        // Implement toArray logic
        return null;
    }

    @Override
    public boolean remove(Object o) {
        // Implement remove logic
        return false;
    }

    @Override
    public boolean containsAll(Collection<?> c) {
        // Implement containsAll logic
        return false;
    }

    @Override
    public boolean addAll(Collection<? extends E> c) {
        // Implement addAll logic
        return false;
    }

    @Override
    public boolean removeAll(Collection<?> c) {
        // Implement removeAll logic
        return false;
    }

    @Override
    public boolean retainAll(Collection<?> c) {
        // Implement retainAll logic
        return false;
    }

    @Override
    public void clear() {
        // Implement clear logic
    }
}