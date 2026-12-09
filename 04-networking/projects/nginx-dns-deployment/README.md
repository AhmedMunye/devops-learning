# NGINX Web Server Deployment with AWS EC2 and Cloudflare DNS

## Project Overview

As part of the Networking Fundamentals module at CoderCo DevOps Academy, I deployed a publicly accessible NGINX web server on an AWS EC2 instance and configured Cloudflare DNS to connect a custom domain to the server.

This project demonstrates the practical application of networking concepts, including DNS resolution, public and private IP addresses, TCP ports, HTTP, SSH and network security.

## Objectives

- Provision an Ubuntu EC2 instance on AWS to host a publicly accessible web server.
- Establish a remote SSH connection and install NGINX using the APT package manager.
- Configure AWS security group rules to allow public HTTP access on port 80 and restrict SSH access on port 22 to a trusted IP address.
- Configure a DNS A record in Cloudflare to resolve a custom subdomain to the EC2 instance's public IPv4 address.
- Verify DNS resolution using `dig` and confirm HTTP connectivity by accessing the NGINX welcome page through a web browser.

## Technologies Used

- AWS EC2: Provision and host a virtual server in the cloud.
- Ubuntu: Linux operating system for the EC2 instance.
- NGINX: Serve web content over HTTP.
- Cloudflare: Domain registration and DNS management.
- SSH: Securely access and manage the EC2 instance remotely.
- APT: Install and manage software packages on Ubuntu.
- `dig`: Query DNS records and verify DNS resolution.
- `systemctl`: Manage and verify the status of the NGINX service.
- `ss`: Inspect network sockets and verify listening ports.

## Architecture

The project consists of an Ubuntu EC2 instance running an NGINX web server, with Cloudflare providing DNS management for a custom subdomain.

### Request Flow

1. A user enters `http://nginx.ahmedmunye.com` into their web browser.
2. A DNS lookup is performed to resolve the subdomain to the EC2 instance's public IPv4 address.
3. Cloudflare's authoritative DNS servers provide the configured A record if the answer is not already cached.
4. The browser attempts to establish a TCP connection to the EC2 instance on port 80.
5. The AWS security group permits incoming TCP traffic on port 80.
6. Once the TCP connection is established, the browser sends an HTTP GET request to the NGINX web server.
7. NGINX processes the request and returns an HTTP response containing the default welcome page.
8. The browser renders the received HTML content.

![Project Architecture](diagrams/architecture.drawio.svg)

## Project Result

Successfully deployed an NGINX web server on AWS EC2 and accessed it through the custom subdomain `nginx.ahmedmunye.com`.

![NGINX Welcome Page](screenshots/nginx-domain.png)

## Key Learnings

- Successful DNS resolution does not guarantee web server connectivity.
- AWS security groups control which network traffic can reach an EC2 instance.
- `systemctl` verifies service status, while `ss` identifies listening network sockets.
- Automatically assigned public IPv4 addresses can change after stopping and restarting an EC2 instance. Elastic IPs provide a persistent public IP address.

After completing the project, the EC2 instance was terminated and the Cloudflare DNS record was removed.