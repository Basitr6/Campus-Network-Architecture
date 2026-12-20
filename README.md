![Campus network architecture](docs/cover.svg)

[![Project checks](https://github.com/Basitr6/Campus-Network-Architecture/actions/workflows/project-checks.yml/badge.svg)](https://github.com/Basitr6/Campus-Network-Architecture/actions/workflows/project-checks.yml) · [Portfolio](https://basitrehman.tech/) · [GitHub profile](https://github.com/Basitr6)

# Campus network architecture

A three-tier Cisco Packet Tracer design connects administration, academic buildings and hostels. VLANs separate traffic within each block, and the core uses OSPF to exchange routes.

![Campus topology](Campus%20Network%20Architecture/image.png)

## Explore the lab

[Design notes](Campus%20Network%20Architecture/README.md) · [Device configurations](Campus%20Network%20Architecture/Device%20Configurations) · [Packet Tracer model](Campus%20Network%20Architecture/Packet%20%20Tracer%20Configuration/DCCN%20CEP.pkt)

Open a copy of the model in Cisco Packet Tracer. Start with a workstation, identify its VLAN and gateway, then trace its path to a different building.

| Check | What to compare |
| --- | --- |
| VLAN membership | Match the workstation port to its intended department. |
| Trunk configuration | Compare allowed VLANs and native VLANs at both ends. |
| Routing | Compare OSPF neighbors and learned routes with the core diagram. |

## Automated checks

`python verify_project.py` checks the core configuration for OSPF and interface declarations and confirms that the distribution configurations and model are present. End-to-end connectivity still requires Packet Tracer.
