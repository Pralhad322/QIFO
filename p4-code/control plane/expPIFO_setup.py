from ipaddress import ip_address

p4 = bfrt.expPifo.pipe

# Clear All tables
def clear_all():
    global p4

    # The order is important. We do want to clear from the top, i.e.
    # delete objects that use other objects, e.g. table entries use
    # selector groups and selector groups use action profile members

    # Clear Match Tables
    for table in p4.info(return_info=True, print_info=False):
        if table['type'] in ['MATCH_DIRECT', 'MATCH_INDIRECT_SELECTOR']:
            print("Clearing table {}".format(table['full_name']))
            for entry in table['node'].get(regex=True):
                entry.remove()
    # Clear Selectors
    for table in p4.info(return_info=True, print_info=False):
        if table['type'] in ['SELECTOR']:
            print("Clearing ActionSelector {}".format(table['full_name']))
            for entry in table['node'].get(regex=True):
                entry.remove()
    # Clear Action Profiles
    for table in p4.info(return_info=True, print_info=False):
        if table['type'] in ['ACTION_PROFILE']:
            print("Clearing ActionProfile {}".format(table['full_name']))
            for entry in table['node'].get(regex=True):
                entry.remove()

#clear_all()
ipv4_lpm = p4.Ingress.ipv4_lpm

forward = p4.Ingress.forward
queueID_finder = p4.Ingress.queueID_finder

for i in range(1,16):
    forward.add_with_set_hp(rank_start=2**(i-1),rank_end=2**(i)-1,hp_value=int(i))
for x in range(9):
    qid = 7
    for y in range(8):
        if x >= y:
            queueID_finder.add_with_set_queueID(highPow=x,currentPow=y,qid=int(qid))
            qid -= 1

ipv4_lpm.add_with_send(dst_addr=ip_address('192.168.40.1'),  port=156)
ipv4_lpm.add_with_send(dst_addr=ip_address('192.168.45.1'),  port=148)#1
ipv4_lpm.add_with_send(dst_addr=ip_address('192.168.40.20'),  port=140)
ipv4_lpm.add_with_send(dst_addr=ip_address('192.168.45.20'),  port=132)

prt = bfrt.port.port
bfrt.port.port.add(DEV_PORT=132, SPEED='BF_SPEED_100G', FEC='BF_FEC_TYP_REED_SOLOMON', PORT_ENABLE=True)
bfrt.port.port.add(DEV_PORT=140, SPEED='BF_SPEED_100G', FEC='BF_FEC_TYP_REED_SOLOMON', PORT_ENABLE=True)
bfrt.port.port.add(DEV_PORT=148, SPEED='BF_SPEED_100G', FEC='BF_FEC_TYP_REED_SOLOMON', PORT_ENABLE=True)
bfrt.port.port.add(DEV_PORT=156, SPEED='BF_SPEED_100G', FEC='BF_FEC_TYP_REED_SOLOMON', PORT_ENABLE=True)
# prt.add(DEV_PORT=0, SPEED="BF_SPEED_40G", FEC="BF_FEC_TYP_FC", PORT_ENABLE=1) # port x
# prt.add(DEV_PORT=440, SPEED="BF_SPEED_40G", FEC="BF_FEC_TYP_FC", PORT_ENABLE=1) # port x

def get_pg_info(dev_port, queue_id):
    pipe_num = dev_port >> 7
    entry = bfrt.tf1.tm.port.cfg.get(dev_port, print_ents=False)
    pg_id = entry.data[b'pg_id']
    pg_queue = entry.data[b'egress_qid_queues'][queue_id]

    print('DEV_PORT: {} QueueID: {} --> Pipe: {}, PG_ID: {}, PG_QUEUE: {}'.format(dev_port, queue_id, pipe_num, pg_id, pg_queue))

    return pipe_num, pg_id, pg_queue
myPorts=[132,140,148,156]
bfrt.tf1.tm.port.sched_cfg.mod(dev_port=132, max_rate_enable=True)
bfrt.tf1.tm.port.sched_cfg.mod(dev_port=140, max_rate_enable=True)
bfrt.tf1.tm.port.sched_shaping.mod(dev_port=132, unit='BPS', provisioning='MIN_ERROR', max_rate=20000000, max_burst_size=160)
bfrt.tf1.tm.port.sched_shaping.mod(dev_port=140, unit='BPS', provisioning='MIN_ERROR', max_rate=20000000, max_burst_size=160)

for port_number in myPorts:
    for queue_id in range(8):
        pipe_num, pg_id, pg_queue=get_pg_info(port_number, queue_id)
        bfrt.tf1.tm.queue.sched_cfg.mod(pipe=pipe_num, pg_id=pg_id, pg_queue=pg_queue, min_priority=queue_id,max_priority=queue_id)
bfrt.complete_operations()

# # Final programming
print("""
# ******************* PROGAMMING RESULTS *****************
# """)
print ("Table ipv4_lpm:")
ipv4_lpm.dump(table=True)
print ("Table forward:")
forward.dump(table=True)
print ("Table queueID_finder:")
queueID_finder.dump(table=True)
