/* -*- P4_16 -*- */
/* Start from the "apply" function to read the code with comments */

#include <core.p4>
#include <tna.p4>

/*************************************************************************
 ************* C O N S T A N T S    A N D   T Y P E S  *******************
**************************************************************************/

#define B 500
#define expPifo_PORT 5555
#define expPifoWORKER_PORT 5556
#define window_size 15000
#define shallow_buffer 9*B/10

typedef bit<8> ip_protocol_t;
const ip_protocol_t IP_PROTOCOLS_TCP = 6;
const ip_protocol_t IP_PROTOCOLS_UDP = 17;
const bit<16> ETHERTYPE_TPID = 0x8100;
const bit<16> ETHERTYPE_IPV4 = 0x0800;

/* Table Sizes */

#ifdef USE_ALPM
const int IPV4_LPM_SIZE  = 400*1024;
#else
const int IPV4_LPM_SIZE  = 12288;
#endif

const int BufferSize=64;
const int scale1=1;
const int scale2=2;
const int scale3=4;
const int scale4=8;
const int scale5=16;
const int scale6=32;
const int scale7=64;


#ifdef USE_STAGE
#define STAGE(n) @stage(n)
#else
#define STAGE(n)
#endif

typedef bit<48>   mac_addr_t;
typedef bit<32>   ipv4_addr_t;

/*************************************************************************
 ***********************  H E A D E R S  *********************************
 *************************************************************************/

/*  Define all the headers the program will recognize             */
/*  The actual sets of headers processed by each gress can differ */

/* Standard ethernet header */
header ethernet_h {
    mac_addr_t    dst_addr;
    mac_addr_t    src_addr;
    bit<16>  ether_type;
}

header ipv4_h {
    bit<4>       version;
    bit<4>       ihl;
    bit<8>       diffserv;
    bit<16>      total_len;
    bit<16>      identification;
    bit<3>       flags;
    bit<13>      frag_offset;
    bit<8>       ttl;
    bit<8>       protocol;
    bit<16>      hdr_checksum;
    ipv4_addr_t  src_addr;
    ipv4_addr_t  dst_addr;
}

header tcp_h {
    bit<16>  src_port;
    bit<16>  dst_port;
    bit<32>  seq_no;
    bit<32>  ack_no;
    bit<4>   data_offset;
    bit<4>   res;
    bit<8>   flags;
    bit<16>  window;
    bit<16>  checksum;
    bit<16>  urgent_ptr;
}

header udp_h {
    bit<16> src_port;
    bit<16> dst_port;
    bit<16> hdr_length;
    bit<16> checksum;
}
header expPifo_h {
    bit<16> rank;
}

/*************************************************************************
 **************  I N G R E S S   P R O C E S S I N G   *******************
 *************************************************************************/

    /***********************  H E A D E R S  ************************/

struct my_ingress_headers_t {
    ethernet_h          ethernet;
    ipv4_h              ipv4;
    tcp_h               tcp;
    udp_h               udp;
    expPifo_h           expPifo;

}

    /******  G L O B A L   I N G R E S S   M E T A D A T A  *********/

struct my_ingress_metadata_t {
    bit<5>        qid;
    bit<32>       rank;
    bit<5>        hp;
    bit<5>        highPow;
    bit<5>        currentPow;
    bit<32>       tmp;
    bit<5> 	  bin;
    bit<32> 	  rank_range;
}

    /***********************  P A R S E R  **************************/

parser TofinoIngressParser(
        packet_in pkt,
        inout my_ingress_metadata_t meta,
        out ingress_intrinsic_metadata_t ig_intr_md) {
    state start {
        pkt.extract(ig_intr_md);
        transition select(ig_intr_md.resubmit_flag) {
            1 : parse_resubmit;
            0 : parse_port_metadata;
        }
    }

    state parse_resubmit {
        // Parse resubmitted packet here.
		pkt.advance(64); 
        transition accept;
    }

    state parse_port_metadata {
        pkt.advance(64);  //tofino 1 port metadata size
        transition accept;
    }
}


parser IngressParser(packet_in        pkt,
    /* User */    
    out my_ingress_headers_t          hdr,
    out my_ingress_metadata_t         meta,
    /* Intrinsic */
    out ingress_intrinsic_metadata_t  ig_intr_md)
{

	TofinoIngressParser() tofino_parser;
    state start {
        tofino_parser.apply(pkt, meta, ig_intr_md);
        transition meta_init;
    }
	/* User Metadata Initialization */
    state meta_init {
	meta.rank_range=0;
        meta.qid=0;
	meta.rank=0;
        meta.tmp=0;
        meta.hp = 0;
        meta.bin = 0;
        meta.currentPow=0;
        transition parse_ethernet;
    }

    state parse_ethernet {
        pkt.extract(hdr.ethernet);
        transition select(hdr.ethernet.ether_type) {
            ETHERTYPE_IPV4 :  parse_ipv4;
            default :  accept;
        }
    }

    state parse_ipv4 {
        pkt.extract(hdr.ipv4);
        //ipv4_checksum.add(hdr.ipv4);
        //ig_intr_md.checksum_err = ipv4_checksum.verify();
        transition select(hdr.ipv4.protocol) {
            IP_PROTOCOLS_TCP : parse_tcp;
            IP_PROTOCOLS_UDP : parse_udp;
            default : accept;
        }              
    }

    state parse_tcp {
        pkt.extract(hdr.tcp);
        transition parse_expPifo;
    }

	state parse_udp {
		pkt.extract(hdr.udp);
		transition select(hdr.udp.dst_port) {
			expPifo_PORT: parse_expPifo;
			default: accept;
		}
	}

 	state parse_expPifo {
        pkt.extract(hdr.expPifo);
        transition accept;
    }
}

    /***************** M A T C H - A C T I O N  *********************/

control Ingress(
    /* User */
    inout my_ingress_headers_t                       hdr,
    inout my_ingress_metadata_t                      meta,
    /* Intrinsic */
    in    ingress_intrinsic_metadata_t               ig_intr_md,
    in    ingress_intrinsic_metadata_from_parser_t   ig_prsr_md,
    inout ingress_intrinsic_metadata_for_deparser_t  ig_dprsr_md,
    inout ingress_intrinsic_metadata_for_tm_t        ig_tm_md)
{

    action send(PortId_t port) {
        ig_tm_md.ucast_egress_port = port;
    }

    action drop() {
        ig_dprsr_md.drop_ctl = 1;
    }
 
    table ipv4_lpm {
        key     = { hdr.ipv4.dst_addr : exact; }
        actions = { send; drop; }
        
        default_action = send(64);
        size           = IPV4_LPM_SIZE;
    }
    
    /* we use a register to track the ranks in a sliding window size of w */
    Register<bit<32>, _>(32w1) window_size_reg;    
        RegisterAction<bit<32>, bit<32>, bit<32>>(window_size_reg) window_size_reg_write = {
        void apply(inout bit<32> value, out bit<32> read_value){
			if (value == window_size) {
		        value = 0;
				read_value = value;
			}
			else {
				value = value+ 1;
				read_value = value;
			}
        }
    };

    /* registers to track max values of ranks*/
    Register<bit<32>, _>(32w1) max_rank_reg;
    RegisterAction<bit<32>, _, bit<32>>(max_rank_reg) max_rank_reg_write_action = {
        void apply(inout bit<32> value, out bit<32> read_value){
			if((bit<32>) meta.currentPow > value)
				{
		            value = (bit<32>) meta.currentPow;
                    read_value = value;
			}
            else
                read_value=value;
        }
    };
    RegisterAction<bit<32>, _, bit<32>>(max_rank_reg) max_rank_reg_reset_action = {
        void apply(inout bit<32> value, out bit<32> read_value){
		    value = (bit<32>) meta.currentPow;
            read_value=value;
        }
    };

    action enqueue_to_queue0(){ 
		ig_tm_md.qid = (bit<5>)0;
	}

    action enqueue_to_queue1(){ 
		ig_tm_md.qid = (bit<5>)1;
	}

    action enqueue_to_queue2(){ 
		ig_tm_md.qid = (bit<5>)2;
	}

    action enqueue_to_queue3(){ 
		ig_tm_md.qid = (bit<5>)3;
	}

    action enqueue_to_queue4(){ 
		ig_tm_md.qid = (bit<5>)4;
	}

    action enqueue_to_queue5(){ 
		ig_tm_md.qid = (bit<5>)5;
	}

    action enqueue_to_queue6(){ 
		ig_tm_md.qid = (bit<5>)6;
	}

    action enqueue_to_queue7(){ 
		ig_tm_md.qid = (bit<5>)7;
	}

 
    action check_window(){
		meta.rank_range=(bit<32>)window_size_reg_write.execute(0);
	}

    table do_check_window{
		actions = {	check_window;}
        size = 1;
		default_action = check_window();
	}

    action check_rank(){
		meta.hp =(bit<5>) max_rank_reg_write_action.execute(0);
        meta.highPow=meta.hp;
	}
    table do_check_rank{
		actions = {	check_rank;}
        size = 1;
		default_action = check_rank();
	}

    table do_enqueue_to_queue0{
		actions = {	enqueue_to_queue0;}
        size = 1;
		default_action = enqueue_to_queue0();
	}

    table do_enqueue_to_queue1{
		actions = {	enqueue_to_queue1;}
        size = 1;
		default_action = enqueue_to_queue1();
	}

    table do_enqueue_to_queue2{
		actions = {	enqueue_to_queue2;}
        size = 1;
		default_action = enqueue_to_queue2();
	}

    table do_enqueue_to_queue3{
		actions = {	enqueue_to_queue3;}
        size = 1;
		default_action = enqueue_to_queue3();
	}

    table do_enqueue_to_queue4{
		actions = {	enqueue_to_queue4;}
        size = 1;
		default_action = enqueue_to_queue4();
	}

    table do_enqueue_to_queue5{
		actions = {	enqueue_to_queue5;}
        size = 1;
		default_action = enqueue_to_queue5();
	}

    table do_enqueue_to_queue6{
		actions = {	enqueue_to_queue6;}
        size = 1;
		default_action = enqueue_to_queue6();
	}

    table do_enqueue_to_queue7{
		actions = {	enqueue_to_queue7;}
        size = 1;
		default_action = enqueue_to_queue7();
	}

    action set_queueID(bit<5> qid){ 
		meta.qid = qid ;
	 }
    // check the current rank using rank match and find the power of two number
    // that is greater than the current rank
    action set_hp(bit<5> hp_value){ 
		// meta.hp = hp_value ;
		meta.currentPow = hp_value ;
	 }
	action miss(){
		ig_dprsr_md.drop_ctl = 0x1; //drop packet	
	}
   table forward {
        key = {
            hdr.expPifo.rank : range;
        }
        actions = {
            set_hp;
        }
        // const default_action = set_hp;
        size = 512;
    }

    action set_rank(){ 
	hdr.expPifo.rank =(bit<16>) hdr.ipv4.src_addr[7:0];
	 }
   table set_SRCIP_rank {
        key = {
            hdr.ipv4.src_addr : exact;
        }
        actions = {
            set_rank;
        }
        const default_action = set_rank();
        size = 512;
    }

    table queueID_finder {
        key = {
            meta.highPow : exact;
            meta.currentPow : exact;
        }
        actions = {
            set_queueID;
        }
        const default_action = set_queueID(0);
        size = 512;
    }

    apply {
        if (hdr.ipv4.isValid()) {
            @stage(1){
            set_SRCIP_rank.apply();
            forward.apply();
            do_check_rank.apply();
            ipv4_lpm.apply();
            }   
            @stage(2){
            do_check_window.apply();
            // reset the sliding window for the next round
                if(meta.rank_range == window_size){
                    max_rank_reg_reset_action.execute(0);
                }  
            }

            @stage(3){
                queueID_finder.apply();
                meta.bin=meta.qid;
            }
            @stage(4){
            if(meta.bin == 0){
              do_enqueue_to_queue0.apply();
            } else if (meta.bin== 1) {
              do_enqueue_to_queue1.apply();
            } else if (meta.bin== 2) {
              do_enqueue_to_queue2.apply();
            } else if (meta.bin== 3) {
              do_enqueue_to_queue3.apply();
            } else if (meta.bin== 4) {
              do_enqueue_to_queue4.apply();
            } else if (meta.bin== 5) {
              do_enqueue_to_queue5.apply();
            } else if (meta.bin== 6) {
              do_enqueue_to_queue6.apply();
            } else if (meta.bin== 7) {
              do_enqueue_to_queue7.apply();
            }
            }
            @stage(5){  
            // No need for egress processing, skip it and use empty controls for egress.
			ig_tm_md.bypass_egress = 1w1;
            }
        }
    }              
 }

    /*********************  D E P A R S E R  ************************/

control IngressDeparser(packet_out pkt,
    /* User */
    inout my_ingress_headers_t                       hdr,
    in    my_ingress_metadata_t                      meta,
    /* Intrinsic */
    in    ingress_intrinsic_metadata_for_deparser_t  ig_dprsr_md)
{
    apply {
        pkt.emit(hdr);
    }
}

/*************************************************************************
 ****************  E G R E S S   P R O C E S S I N G   *******************
 *************************************************************************/

/***********************  H E A D E R S  ************************/

struct my_egress_headers_t {
    ethernet_h          ethernet;
    ipv4_h              ipv4;
    udp_h               udp;
}

/********  G L O B A L   E G R E S S   M E T A D A T A  *********/

struct my_egress_metadata_t {

}

    /***********************  P A R S E R  **************************/

parser EgressParser(packet_in        pkt,
    /* User */
    out my_egress_headers_t          hdr,
    out my_egress_metadata_t         meta,
    /* Intrinsic */
    out egress_intrinsic_metadata_t  eg_intr_md)
{
    state start {
        transition accept;
    }
}

/***************** M A T C H - A C T I O N  *********************/

control Egress(
    /* User */
    inout my_egress_headers_t                          hdr,
    inout my_egress_metadata_t                         meta,
    /* Intrinsic */    
    in    egress_intrinsic_metadata_t                  eg_intr_md,
    in    egress_intrinsic_metadata_from_parser_t      eg_prsr_md,
    inout egress_intrinsic_metadata_for_deparser_t     eg_dprsr_md,
    inout egress_intrinsic_metadata_for_output_port_t  eg_oport_md)
{
	apply {}
}

/*********************  D E P A R S E R  ************************/

control EgressDeparser(packet_out pkt,
    /* User */
    inout my_egress_headers_t                       hdr,
    in    my_egress_metadata_t                      meta,
    /* Intrinsic */
    in    egress_intrinsic_metadata_for_deparser_t  eg_dprsr_md)
{
    apply {
        pkt.emit(hdr);
    }
}

/************ F I N A L   P A C K A G E ******************************/
Pipeline(
    IngressParser(),
    Ingress(),
    IngressDeparser(),
    EgressParser(),
    Egress(),
    EgressDeparser()
) pipe;

Switch(pipe) main;
