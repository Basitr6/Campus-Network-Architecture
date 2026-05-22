# Design and Implementation of a Secure and Scalable Campus Network

##  Project Overview
This repository contains the complete network architecture, Cisco Packet Tracer simulation, and device configurations for a highly available, secure, and scalable campus data communication network. 

The objective of this Complex Engineering Problem (CEP) was to transition a legacy, congested flat network into a Cisco Three Tier Hierarchical Model capable of seamlessly handling Data, Voice (VoIP), and IoT traffic across multiple distinct physical blocks (Admin, Academic, and Hostels).

##  Network Topology
![alt text](image.png)
## ⚙️ Core Technologies & Protocols Implemented
* **Variable Length Subnet Masking (VLSM):** Engineered a highly optimized IPv4 addressing scheme to prevent IP wastage across dense hostel environments and point-to-point (P2P) router links.
* **Layer 2 Segmentation (VLANs & 802.1Q):** Isolated departmental broadcast domains separating Admin Data, Admin Voice, Academic traffic, and IoT devices.
* **Inter-VLAN Routing:** Configured a Router-on-a-Stick (ROAS) architecture using sub-interfaces at the distribution layer.
* **Dynamic Routing (OSPF):** Deployed Multi-Area Open Shortest Path First (OSPF) across the campus backbone to ensure mathematical path calculation and automated failover.
* **Cyber-Security (ACLs):** Engineered Extended Access Control Lists to create network-layer firewalls, actively blocking unauthorized subnets from accessing the centralized Secure Data Server (verified via ICMP Type 3/Code 13 drops).
* **Quality of Service (QoS):** Configured Class-Based Weighted Fair Queuing (CBWFQ) targeting DSCP EF tags to guarantee 30% priority bandwidth for enterprise VoIP and video conferencing.

##  How to Run the Simulation
1. Download and install [Cisco Packet Tracer](https://www.netacad.com/courses/packet-tracer).
2. Clone this repository: `git clone https://github.com/yourusername/Campus-Network-Architecture.git`
3. Open the `PacketTracer_Simulation/Campus_Network_Final.pkt` file.
4. Allow a few seconds for the OSPF adjacencies to form and the spanning-tree ports to transition to a forwarding state.
5. Use the PC command prompts to verify connectivity or test the ACL security by pinging the Secure Data Server (`172.16.9.10`) from a Hostel PC.

