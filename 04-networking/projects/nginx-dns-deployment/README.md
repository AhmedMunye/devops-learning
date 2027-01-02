# NGINX Web Server Deployment on AWS EC2

## Overview

Deployed a publicly accessible NGINX web server on an AWS EC2
instance running Ubuntu, with Cloudflare DNS resolving a custom
subdomain to the server's public IPv4 address.

The project demonstrates cloud infrastructure provisioning,
DNS configuration, network security and remote Linux
administration.

## Architecture

![Architecture Diagram](diagrams/architecture.drawio.svg)

### Request Flow

1. The browser resolves `nginx.ahmedmunye.com` through DNS.
2. DNS resolution returns the EC2 instance's public IPv4 address.
3. The browser establishes a TCP connection on port 80.
4. The AWS security group permits incoming HTTP traffic.
5. NGINX processes the HTTP request and returns the requested content.

## Technology Stack

| Technology | Purpose |
|---|---|
| AWS EC2 | Cloud infrastructure |
| Ubuntu | Server operating system |
| NGINX | HTTP web server |
| Cloudflare | DNS management |
| SSH | Remote server administration |

## Implementation

- Provisioned an Ubuntu EC2 instance.
- Established remote access using SSH.
- Installed and configured NGINX using APT.
- Configured security group rules to permit public HTTP access
  on port 80 and restrict SSH access on port 22 to a trusted IP address.
- Configured a Cloudflare DNS A record pointing to the EC2
  instance's public IPv4 address.

## Verification

Verified the NGINX service status:

```bash
systemctl status nginx
```

Confirmed listening network sockets:

```bash
ss -tulnp
```

Verified DNS resolution:

```bash
dig nginx.ahmedmunye.com
```

Successfully accessed the NGINX welcome page through the
configured subdomain.

![NGINX Welcome Page](screenshots/nginx-domain.png)

## Technical Learnings

- Successful DNS resolution does not guarantee application
  connectivity.
- AWS security groups control network access independently
  of the application running on the instance.
- Service status and listening sockets provide different
  information when troubleshooting connectivity.
- Automatically assigned public IPv4 addresses can change
  after an EC2 instance is stopped and restarted. Elastic IPs
  provide a persistent alternative.

## Project Status

Deployment and connectivity were successfully verified.

The EC2 instance was subsequently terminated and the DNS
record removed to avoid unnecessary resource usage.
