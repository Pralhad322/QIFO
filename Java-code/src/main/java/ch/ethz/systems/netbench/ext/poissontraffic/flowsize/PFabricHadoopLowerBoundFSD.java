package ch.ethz.systems.netbench.ext.poissontraffic.flowsize;
import ch.ethz.systems.netbench.core.log.SimulationLogger;

public class PFabricHadoopLowerBoundFSD extends FlowSizeDistribution {

    public PFabricHadoopLowerBoundFSD() {
        super();
        SimulationLogger.logInfo("Flow planner flow size dist.", "pFabric hadoop lower bound discrete");
    }

    @Override
    public long generateFlowSizeByte() {
        double outcome = independentRng.nextDouble();

        if (outcome >= 0.0 && outcome < 0.01728594) {
            return 325;
        } else if (outcome >= 0.01728594 && outcome < 0.022426176) {
            return 1177;
        } else if (outcome >= 0.022426176 && outcome < 0.027658305) {
            return 4264;
        } else if (outcome >= 0.027658305 && outcome < 0.06) {
            return 15443;
        } else if (outcome >= 0.06 && outcome < 0.104879491) {
            return 28000;
        } else if (outcome >= 0.104879491 && outcome < 0.335908276) {
            return 37323;
        } else if (outcome >= 0.335908276 && outcome < 0.515476971) {
            return 51067;
        } else if (outcome >= 0.515476971 && outcome < 0.641894623) {
            return 74908;
        } else if (outcome >= 0.641894623 && outcome < 0.772500294) {
            return 93293;
        } else if (outcome >= 0.772500294 && outcome < 0.889446481) {
            return 141819;
        } else if (outcome >= 0.889446481 && outcome < 0.957208265) {
            return 237853;
        } else if (outcome >= 0.957208265 && outcome < 0.965639401) {
            return 573344;
        } else if (outcome >= 0.965639401 && outcome < 0.9687178) {
            return 2076744;
        } else if (outcome >= 0.9687178 && outcome < 0.974237092) {
            return 7521945;
        } else if (outcome >= 0.974237092 && outcome < 0.983862831) {
            return 27244995;
        } else if (outcome >= 0.983862831 && outcome < 1.0) {
            return 98686787;
        } else { // outcome == 1.0
            return 223092956;
        }
    }
}
