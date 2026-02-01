# VirtualBox Microservice Deployment

## Project Overview
This project demonstrates a distributed microservice architecture across three VirtualBox VMs running Ubuntu Server 24.04 LTS.

## Architecture
- **Node 1 (Frontend):** Nginx Web Server acting as a reverse proxy.
- **Node 2 (Backend):** Python Flask REST API.
- **Node 3 (Database):** Redis Key-Value Store.

## Network Configuration
The VMs are connected via a VirtualBox "Internal Network" with the following static IPs:
- VM1: 192.168.10.1
- VM2: 192.168.10.2
- VM3: 192.168.10.3

## How to Run
1. Provision 3 VMs with Ubuntu Server.
2. Configure Netplan with the static IPs listed above.
3. Install dependencies (`apt install nginx`, `pip install flask redis`, `apt install redis-server`).
4. Copy the source code from the respective folders to the VMs.