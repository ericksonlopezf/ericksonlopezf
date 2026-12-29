# 🚀 Production Deployment Guide

Step-by-step guide to deploying the `ericksonlopezf` ecosystem to production. Covers everything from account creation to final automated CI/CD deployment.

**Estimated time:** 2–3 hours (first time)

---

## 📑 Table of Contents

- [Phase 0 — Prerequisites](#phase-0--prerequisites)
- [Phase 1 — Publish NuGet Packages](#phase-1--publish-nuget-packages)
- [Phase 2 — Provision PostgreSQL Database](#phase-2--provision-postgresql-database)
- [Phase 3 — Deploy Backend API (Droplet + Docker)](#phase-3--deploy-backend-api-droplet--docker)
- [Phase 4 — Deploy Angular Frontend](#phase-4--deploy-angular-frontend)
- [Phase 5 — DNS and Networking](#phase-5--dns-and-networking)
- [Phase 6 — Production Security](#phase-6--production-security)
- [Phase 7 — Monitoring and Observability](#phase-7--monitoring-and-observability)
- [Phase 8 — Final Verification](#phase-8--final-verification)
- [GitHub Secrets Reference](#github-secrets-reference)
- [Troubleshooting](#troubleshooting)
- [Complete Release Flow (Strict Order)](#complete-release-flow-strict-order)

---

## Phase 0 — Prerequisites

### Required Accounts

| Service | Purpose | URL |
|---|---|---|
| **GitHub** | Repositories + CI/CD | https://github.com |
| **NuGet.org** | Public .NET packages | https://www.nuget.org |
| **DigitalOcean** | Backend API + PostgreSQL | https://www.digitalocean.com |
| **Cloudflare** | Frontend SPA (Pages) | https://www.cloudflare.com |

### Local Tools

| Tool | Version | Verify |
|---|---|---|
| .NET SDK | 10.0+ | `dotnet --version` |
| Node.js | 22+ | `node --version` |
| Docker Desktop | Latest | `docker --version` |
| Git | 2.40+ | `git --version` |
| doctl (DigitalOcean CLI) | Latest | `doctl version` |

### Install doctl

```bash
# Windows (winget)
winget install DigitalOcean.Doctl

# macOS
brew install doctl

# Linux
snap install doctl
```

```bash
# Authenticate
doctl auth init
# Paste your DigitalOcean API token
```

---

## Phase 1 — Publish NuGet Packages

The packages `EricksonLopez.SharedKernel` (`dotnet-shared-kernel`) and `EricksonLopez.DapperExtensions.PostgreSql` (`dotnet-dapper-extensions`) must be published to NuGet.org **before** deploying the API, as the API consumes them as dependencies.

### 1.1 Configure Trusted Publishing on NuGet.org

Instead of using long-lived API keys, we use **Trusted Publishing** (OIDC) for enhanced security.
For **both repositories** (`dotnet-shared-kernel` and `dotnet-dapper-extensions`):

1. Sign in to https://www.nuget.org
2. Navigate to your account and select **Trusted Publishing**.
3. Create a new trusted publishing policy (*Create Policy*) filling in the form with the following details:
   - **Policy Name**: `dotnet-shared-kernel-publish` (Or any descriptive identifier)
   - **Package Owner**: Select your NuGet profile (e.g. `ericksonlopezf`). This is the username you use on nuget.org.
   - **Repository Owner**: `ericksonlopezf` (Your GitHub username or organization)
   - **Repository**: `dotnet-shared-kernel` (The exact repository name. Repeat this entire process later for `dotnet-dapper-extensions`)
   - **Workflow File**: `publish.yml` (The exact workflow filename in GitHub Actions, without the `.github/workflows/` prefix)
   - **Environment**: *(Leave blank unless using GitHub Actions environments)*

### 1.2 Configure GitHub Actions (publish.yml)

The CI/CD workflow must be configured to request an OIDC token and use it to publish the package. No NuGet secret creation is required in GitHub.

Ensure that the publish job in your `publish.yml` includes `id-token` permissions and the login step:

```yaml
jobs:
  publish:
    permissions:
      id-token: write # Required to request OIDC token from GitHub
      contents: write # Required if workflow also creates GitHub Releases
    steps:
      # ... (checkout, build, and pack steps) ...
      
      - name: NuGet login
        uses: NuGet/login@v1
        id: login
        with:
          user: ericksonlopezf # Must EXACTLY match 'Package Owner' in NuGet.org policy
          
      - name: NuGet push
        run: dotnet nuget push artifacts/*.nupkg --api-key ${{ steps.login.outputs.NUGET_API_KEY }} --source https://api.nuget.org/v3/index.json
```

### 1.3 Publish `dotnet-shared-kernel` (First)

> ⚠️ **Order matters:** `dotnet-dapper-extensions` depends on `dotnet-pagination`, `dotnet-resilience`, and `dotnet-sql-builder`. Publish upstream waves first.

```bash
cd dotnet-shared-kernel

# Ensure all tests pass
dotnet test --configuration Release

# Create tag and push (triggers publish.yml workflow)
git tag v1.0.0
git push origin v1.0.0
```

**Automated workflow execution:**
```
Tag push → dotnet build → dotnet test → dotnet pack → nuget push → GitHub Release
```

Verify at https://www.nuget.org/packages/EricksonLopez.SharedKernel (indexing may take ~5 minutes).

### 1.4 Publish `dotnet-dapper-extensions`

```bash
cd dotnet-dapper-extensions

# Wait for upstream dependencies to be indexed on NuGet (~5 min)
dotnet test --configuration Release

git tag v3.0.0
git push origin v3.0.0
```

Verify at https://www.nuget.org/packages/EricksonLopez.DapperExtensions.PostgreSql

### 1.5 Publish `testing-patterns-dotnet` Reports (GitHub Pages)

Unlike the previous repositories, `testing-patterns-dotnet` does not publish a NuGet package; instead, it generates test quality reports (such as Stryker.NET's *Mutation Score*) and exposes them as a static website via GitHub Pages.

To ensure proper publication:

1. **Configure GitHub Pages in the repository:**
   - Navigate to your `testing-patterns-dotnet` repository on GitHub.
   - Go to **Settings** > **Pages**.
   - Under **Build and deployment** -> **Source**, ensure **GitHub Actions** is selected. This authorizes the workflow to deploy.
2. **Automated deployment:**
   - **No tag creation required.** The continuous integration pipeline (`ci.yml`) is configured with the condition `if: github.ref == 'refs/heads/main'`. Every direct push or merged Pull Request into the `main` branch compiles and publishes the report fully automatically.
3. **Verify deployment:**
   - Once the action completes, view the interactive report at your assigned GitHub Pages URL, typically: `https://ericksonlopezf.github.io/testing-patterns-dotnet/`

---

## Phase 2 — Provision PostgreSQL Database

Two architectural paths are available for the database. Choose one before proceeding:

| | **Option A: Managed Database** | **Option B: PostgreSQL on the Droplet** ✅ |
|---|---|---|
| **Cost** | $15/mo minimum | $0 extra (uses Droplet resources) |
| **Maintenance** | DO manages everything | Self-managed |
| **Backups** | Automated PITR included | Manual or via cron |
| **Failover** | Automated | Not available |
| **Ideal For** | Commercial production | **Portfolio and personal projects** |

---

### Option A: DigitalOcean Managed Database ($15/mo)

If the system scales in the future and requires PITR, automated failover, and zero maintenance. In DO Dashboard → **Databases** → **Create Database Cluster**:

**Available Engines:**
| Category | Engine | Version |
|---|---|---|
| Application | **PostgreSQL** ✅ | v18 |
| Application | MongoDB | v8.0 |
| Application | MySQL | v8.4 |
| Streaming & Caching | Kafka | v3.8 |
| Streaming & Caching | Valkey (Redis compatible) | v8 |
| Search & Vector | OpenSearch | v2.19 |

Select **PostgreSQL v18** and choose the edition:

#### Choose an Edition

| | **Standard Edition** ✅ | **Advanced Edition** (Preview) |
|---|---|---|
| **Ideal For** | Development and simple production | High availability and scalability |
| **Maximum Size** | < 5 TiB | Up to 30 TiB |
| **Insights** | Standard | Advanced + troubleshooting |
| **Failover** | In minutes | In seconds |
| **Configurability** | Basic with essential extensions | Extended |
| **Scaling** | Manual | Elastic within minutes |
| **Pricing** | Low (dev/test) | Higher |

> ⚠️ **IMPORTANT:** Edition selection **is permanent** once the cluster is created. It cannot be altered later.

For portfolio workloads: **Standard Edition** is fully sufficient.

#### Choose a Database Configuration

> ✅ Unlike the edition, **the compute plan can be changed** at any time after cluster creation.

**Basic — Shared CPU** (CPU shared among neighboring Droplets, variable throughput):

| Plan | vCPU | RAM | Min Storage | Connections | CPU Option |
|---|---|---|---|---|---|
| **$15.15/mo** ✅ | 1 | 1 GB | 10 GiB | 22 | Regular (SSD) |
| $30.45/mo | 1 | 2 GB | 30 GiB | 47 | Regular (SSD) |
| $60.90/mo | 2 | 4 GB | 60 GiB | 97 | Regular (SSD) |
| $122.10/mo | 4 | 8 GB | 140 GiB | 197 | Regular (SSD) |

*Basic CPU Options: Regular (SSD), Premium AMD (NVMe), Premium Intel (NVMe)*

**General Purpose — Dedicated CPU** (exclusive vCPU access, consistent performance):

| Plan | vCPU | RAM | Min Storage | Connections |
|---|---|---|---|---|
| $113.45/mo | 2 | 8 GB | 30 GiB | 197 |
| $227.05/mo | 4 | 16 GB | 70 GiB | 397 |
| $446.40/mo | 8 | 32 GB | 160 GiB | 797 |
| $899.40/mo | 16 | 64 GB | 360 GiB | 997 |

*General Purpose CPU Options: Regular (SSD), Premium Intel (NVMe)*

For portfolio workloads: **Basic → Regular → $15.15/mo** (1 vCPU / 1 GB RAM / 10 GiB).

#### Choose a Storage Size

> ✅ Storage **can be scaled up or down** at any time without downtime.

| Field | Value |
|---|---|
| **Storage size** | 40 GiB (plan minimum) |
| **Additional cost** | $8.60/mo for 40 GiB |
| **Supported range** | 40 GiB – 200 GiB |

**Autoscale Storage:**
- ✅ Enable **"Enable Storage Autoscaling"**
  - **Threshold:** 80% (scales automatically when 80% full)
  - **Increment:** 10 GiB per expansion
  - Prevents the database from entering read-only mode due to storage exhaustion.

#### High Availability (Standby Nodes)

| Option | Uptime | Additional Price | When to Use |
|---|---|---|---|
| **No standby node** ✅ | 99.5% (Automated failover) | $0 | Portfolio, development |
| Add one standby node | **99.95%** (RECOMMENDED) | +$142.60/mo | Commercial production |
| Add two standby nodes | 99.95% | +$285.20/mo | Mission-critical |

> The standby node option automatically replaces the primary node if it fails, ensuring continuous data availability.

For portfolio workloads: **No standby node** — saves $142/mo and 99.5% uptime is fully sufficient.

```bash
# Create via CLI (Standard Edition, Basic $15.15, without standby)
doctl databases create enterprise-db \
  --engine pg \
  --version 18 \
  --size db-s-1vcpu-1gb \
  --region nyc3 \
  --num-nodes 1

# Retrieve connection string
doctl databases connection enterprise-db --format URI
```

#### Finalize and Create

| Field | Value | Rules |
|---|---|---|
| **Datacenter region** | New York • Datacenter 3 • **NYC3** | Select the same region as the Droplet |
| **Database cluster name** | `enterprise-db` | Lowercase, 3-43 characters, alphanumeric and hyphens only |
| **Select a project** | `first-project` (or your active project) | Groups resources in DO dashboard |

> ⚠️ **Region critical:** Use **the same region** as your Droplet (NYC2 or NYC3) to minimize latency and data transfer costs between services.

The default name (`db-pgsql-nyc3-22733`) is auto-generated — rename it to something descriptive like `enterprise-db`.

#### Post-Creation: Retrieve Connection String

Once the cluster is provisioned (~3-5 minutes):

1. Go to **DO Dashboard → Databases → your cluster**
2. Click on the **"Connection Details"** tab
3. Select the required format:

| Format | When to Use |
|---|---|
| **Connection string** | For environment variables in .NET / Docker |
| **Connection parameters** | To inspect host, port, user, and password separately |
| **Flags** | For `psql` in CLI |

The connection string for .NET format:
```
Host=db-postgresql-nyc3-XXXXX.ondigitalocean.com;Port=25060;Database=defaultdb;Username=doadmin;Password=YOUR_PASSWORD;SSL Mode=Require;Trust Server Certificate=true
```

> 💡 You can also download the **CA certificate** from the dashboard for strict SSL verification. For most portfolio deployments, `SSL Mode=Require` without CA verification is sufficient.

#### Post-Creation: Configure Trusted Sources (Firewall)

By default, the cluster accepts connections from any IP. **This is a security risk.** Configure the firewall:

1. **DO Dashboard → Databases → your cluster → "Settings" tab**
2. Section **"Trusted Sources"** → click **"Edit"**
3. Add trusted sources:

| Type | Value | Purpose |
|---|---|---|
| **Droplet** | Select `enterprise-api-prod` | Authorizes connection from API |
| **IP** | Your local IP (optional) | For development connectivity from local workstation |

4. Click **"Save"**

```bash
# Alternative: restrict access via CLI using Droplet ID
DROPLET_ID=$(doctl compute droplet get enterprise-api-prod --format ID --no-header)

doctl databases firewalls append YOUR_DB_ID \
  --rule droplet:$DROPLET_ID
```

> ⚠️ Without Trusted Sources configured, anyone with credentials can connect over the public internet. **Always restrict access.**

---

### Option B: PostgreSQL Directly on the Droplet (Recommended for Portfolio)

Zero additional cost. Run PostgreSQL as a Docker container on the same Droplet:

```bash
# Connect to the Droplet
ssh root@YOUR_DROPLET_IP

# Generate a secure password
DB_PASSWORD=$(openssl rand -base64 32)
echo "Save this password: $DB_PASSWORD"

# Run PostgreSQL as a Docker container
docker run -d \
  --name postgres-prod \
  -e POSTGRES_DB=enterprise_api \
  -e POSTGRES_USER=apiuser \
  -e POSTGRES_PASSWORD=$DB_PASSWORD \
  -p 5432:5432 \
  -v pgdata:/var/lib/postgresql/data \
  --restart unless-stopped \
  postgres:17-alpine \
  -c shared_buffers=128MB \
  -c work_mem=16MB \
  -c random_page_cost=1.1

# Verify container is running
docker ps | grep postgres
```

### 2.1 Create the API Database

```bash
# Connect to PostgreSQL in the Droplet
docker exec -it postgres-prod psql -U apiuser -d enterprise_api

# Create DB and user if not already created above
CREATE DATABASE enterprise_api;
CREATE USER apiuser WITH ENCRYPTED PASSWORD 'YOUR_PASSWORD';
GRANT ALL PRIVILEGES ON DATABASE enterprise_api TO apiuser;
\q
```

Connection string for the API (Option B):
```
Host=localhost;Port=5432;Database=enterprise_api;Username=apiuser;Password=YOUR_PASSWORD
```

> ⚠️ If the API runs on the **same** Droplet as PostgreSQL, use `localhost`. If running on a separate Droplet, use the private IP of the database Droplet.

### 2.2 Execute Migrations

```bash
cd dotnet-enterprise-api

# Set production connection string (temporary, for migration only)
$env:ConnectionStrings__DefaultConnection = "Host=YOUR_DROPLET_IP;Port=5432;Database=enterprise_api;Username=apiuser;Password=YOUR_PASSWORD"

dotnet run --project src/EnterpriseApi.Api -- --migrate
# Or execute SQL scripts manually
```

---

## Phase 3 — Deploy Backend API (Droplet + Docker)

### Why a Droplet and Not App Platform?

| | **App Platform** | **Droplet** ✅ |
|---|---|---|
| Control | Limited (PaaS) | Full (VPS) |
| Pricing | $12+/mo | **$4/mo** |
| Docker | Requires paid Container Registry | Direct container execution |
| PostgreSQL | Expensive separate add-on | Self-hosted on same Droplet or dedicated |
| Ideal For | Enterprise production | Portfolio, personal projects |

A **$4/mo** Droplet (1 vCPU, 512 MB RAM, 10 GB SSD) is fully sufficient for a portfolio API.

> The `deploy.yml` workflow should be configured to SSH into the Droplet and execute `docker pull && docker run` instead of using `doctl apps create-deployment`.

---

### 3.1 Create Droplet in DigitalOcean

In DigitalOcean dashboard → **Droplets** → **Create Droplet**:

#### Base Configuration
| Field | Recommended Value |
|---|---|
| **Region** | New York (NYC2) or closest to your users |
| **Image** | **Ubuntu 26.04 (LTS) x64** (Recommended) |
| **Plan** | Basic → Regular → **$4/mo** (1 vCPU, 512 MB RAM, 10 GB SSD) |

#### Volumes Block Storage
- ❌ **Do not enable.** Unnecessary for a portfolio API. Only required when sharing storage across multiple Droplets.

#### Backups
- ✅ **Recommended to enable "Enable automated backups"**
- Select **Daily Backups** ($1.20/mo, 30% of Droplet cost)
  - Each backup retained for 7 days
  - Window: **12:00am – 4:00am** (low traffic)
- Lower-cost alternative: **Weekly Backups** ($0.80/mo, retained 28 days)

#### Networking
| Option | Enable | Rationale |
|---|---|---|
| **Public IPv4 address** | ✅ Yes | Required for public internet access |
| **Public IPv6 address** | ❌ No | Not required for this architecture |

#### Monitoring
- ✅ **Enable "Improved Metrics and monitoring"** — **free** of charge; installs the DigitalOcean agent to monitor CPU, RAM, and disk metrics from the dashboard. Invaluable for diagnostics.

#### Additional Options
| Option | Enable | Rationale |
|---|---|---|
| **Startup scripts** | ❌ No | Setup is executed manually via SSH (step 3.3) |
| **Add a worry-free Managed Database** | ❌ No | $15/mo — prohibitive for portfolio. We host PostgreSQL directly on the Droplet |

#### Quantity and Name
- **Quantity:** `1` (a single Droplet is sufficient)
- **Droplet name:** Change the default name (`ubuntu-s-1vcpu-512mb-10gb-nyc2`) to something descriptive:
  ```
  enterprise-api-prod
  ```
  > Names may contain alphanumeric characters, hyphens, and periods only.

#### Finalize — Project and Tags
- **Select a project:** Select or create a project to organize resources (e.g. `first-project` or `portfolio`). Groups all related cloud resources in the DO dashboard.
- **Tags:** Optional. Add tags such as `api`, `production`, `dotnet` for easy identification.

#### Cost Summary
| Component | Cost |
|---|---|
| Droplet Basic (1 vCPU, 512MB) | $4.00/mo |
| Daily Backups (optional) | $1.20/mo |
| **Total** | **$5.20/mo** (~$0.008/hr) |

#### SSH Key
⚠️ **Mandatory before creating the Droplet.** The "Create Droplet" button will remain locked (displaying *"Select an SSH Key to create this Droplet"*) until a key is associated. See step 3.2.

### 3.2 Create and Upload Your SSH Key

**In Windows (PowerShell):**
```powershell
# Generate SSH key pair
ssh-keygen -t ed25519 -C "github-actions-droplet" -f "$HOME\.ssh\do_droplet"
# When prompted for passphrase: press Enter (no passphrase, required for GitHub Actions)

# View public key (uploaded to DigitalOcean)
Get-Content "$HOME\.ssh\do_droplet.pub"

# View private key (stored as GitHub secret)
Get-Content "$HOME\.ssh\do_droplet"
```

**In macOS/Linux:**
```bash
ssh-keygen -t ed25519 -C "github-actions-droplet" -f ~/.ssh/do_droplet
cat ~/.ssh/do_droplet.pub   # → DigitalOcean
cat ~/.ssh/do_droplet        # → GitHub secret
```

> ⚠️ **Empty passphrase mandatory.** GitHub Actions cannot enter an interactive passphrase. Leave the field empty during key generation.

**Upload to DigitalOcean:**
1. DO Dashboard → **Settings** → **Security** → **SSH Keys** → **Add SSH Key**
2. Paste contents of `do_droplet.pub` (starts with `ssh-ed25519 AAAA...`)
3. Name: `github-actions`
4. Click **Add SSH Key**

**When creating the Droplet:** under **Authentication → SSH Keys**, select `github-actions`.

> 💡 You can also add your personal SSH key to connect directly to the Droplet via `ssh root@IP`.

### 3.3 Configure the Droplet (First Time via SSH)

```bash
# 1. Connect to the Droplet (initial connection)
ssh root@YOUR_DROPLET_IP
```

#### Update System Packages
```bash
apt update && apt upgrade -y
apt install -y curl git ufw fail2ban
```

#### Install Docker Engine
```bash
curl -fsSL https://get.docker.com | sh

# Verify installation
docker --version
docker run hello-world
```

#### Create Dedicated Application User
```bash
# Avoid running application as root (security best practice)
useradd -m -s /bin/bash appuser
usermod -aG docker appuser

# Create application directory
mkdir -p /opt/enterprise-api
chown appuser:appuser /opt/enterprise-api
```

#### Configure Firewall (UFW)
```bash
# Allow SSH (always first, before enabling UFW!)
ufw allow OpenSSH

# Allow API port
ufw allow 8080/tcp

# If using Nginx as reverse proxy (see Phase 5)
ufw allow 80/tcp
ufw allow 443/tcp

# Enable firewall
ufw --force enable
ufw status
```

#### Defend Against Brute-Force Attacks (fail2ban)
```bash
# Enable and start fail2ban service
systemctl enable fail2ban
systemctl start fail2ban

# Verify SSH protection status
fail2ban-client status sshd
```

#### Verify Droplet System State
```bash
# Docker status
systemctl status docker

# Firewall status
ufw status verbose

# Disk space
df -h

# Available memory
free -h
```

### 3.4 Configure Secrets in GitHub

```
GitHub → dotnet-enterprise-api → Settings → Secrets and variables → Actions → New repository secret
```

| Secret | Value | How to Obtain |
|---|---|---|
| `DROPLET_HOST` | Droplet public IPv4 | DO Dashboard → Droplets → your droplet → IPv4 |
| `DROPLET_USER` | `root` | — |
| `DROPLET_SSH_KEY` | Full private key content | `Get-Content ~/.ssh/do_droplet` (Windows) |
| `DB_CONNECTION_STRING` | PostgreSQL connection string | See below |
| `JWT_SECRET_KEY` | Random string with 48+ chars | See below |

**Generate JWT Secret Key:**
```bash
# On Droplet or local workstation
openssl rand -base64 48
# Example: xK9mP2nL8qR5vT1wY4jF7cH0eA3sBd6gN9kM2pQ5rU8vX1yZ
```

**DB_CONNECTION_STRING Formats:**
```bash
# Option A — Managed Database (DO)
Host=db-postgresql-nyc3-XXXXX.ondigitalocean.com;Port=25060;Database=defaultdb;Username=doadmin;Password=YOUR_PW;SSL Mode=Require;Trust Server Certificate=true

# Option B — PostgreSQL on Same Droplet
Host=localhost;Port=5432;Database=enterprise_api;Username=apiuser;Password=YOUR_PW
```

### 3.5 Update deploy.yml for Droplet Deployment

The original `deploy.yml` targeted App Platform. It is updated to connect via SSH to the Droplet:

```yaml
name: Deploy — Droplet

on:
  push:
    tags:
      - "v*.*.*"

jobs:
  deploy:
    name: Build & Deploy to Droplet
    runs-on: ubuntu-latest
    permissions:
      contents: write

    steps:
      - uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683 # v4.2.2

      - name: Extract version from tag
        id: version
        run: echo "VERSION=${GITHUB_REF_NAME#v}" >> $GITHUB_OUTPUT

      - name: Setup .NET
        uses: actions/setup-dotnet@67a3573c9a986a3f9c5547e56da2ab3b136f803d # v4.3.1
        with:
          dotnet-version: |
            10.0.x

      - name: Run tests
        run: |
          dotnet restore
          dotnet build --no-restore --configuration Release
          dotnet test --no-build --configuration Release

      - name: Build Docker image
        run: |
          docker build \
            --tag enterprise-api:${{ steps.version.outputs.VERSION }} \
            --tag enterprise-api:latest \
            -f src/EnterpriseApi.Api/Dockerfile \
            .

      - name: Save Docker image as tar
        run: docker save enterprise-api:latest | gzip > enterprise-api.tar.gz

      - name: Copy image to Droplet via SSH
        uses: appleboy/scp-action@v0.1.7
        with:
          host: ${{ secrets.DROPLET_HOST }}
          username: ${{ secrets.DROPLET_USER }}
          key: ${{ secrets.DROPLET_SSH_KEY }}
          source: enterprise-api.tar.gz
          target: /opt/enterprise-api/

      - name: Deploy on Droplet via SSH
        uses: appleboy/ssh-action@v1.0.3
        with:
          host: ${{ secrets.DROPLET_HOST }}
          username: ${{ secrets.DROPLET_USER }}
          key: ${{ secrets.DROPLET_SSH_KEY }}
          script: |
            cd /opt/enterprise-api
            docker load < enterprise-api.tar.gz
            docker stop enterprise-api || true
            docker rm enterprise-api || true
            docker run -d \
              --name enterprise-api \
              --restart unless-stopped \
              -p 8080:8080 \
              -e ASPNETCORE_ENVIRONMENT=Production \
              -e ConnectionStrings__DefaultConnection="${{ secrets.DB_CONNECTION_STRING }}" \
              -e Jwt__SecretKey="${{ secrets.JWT_SECRET_KEY }}" \
              -e Jwt__Issuer=EnterpriseApi \
              -e Jwt__Audience=EnterpriseApi.Client \
              enterprise-api:latest
            rm enterprise-api.tar.gz

      - name: Create GitHub Release
        uses: softprops/action-gh-release@v2
        with:
          name: "Release ${{ github.ref_name }}"
          body: |
            See [CHANGELOG.md](https://github.com/ericksonlopezf/dotnet-enterprise-api/blob/main/CHANGELOG.md) for details.
          draft: false
          prerelease: ${{ contains(github.ref_name, '-') }}
```

> ⚠️ Ensure `DB_CONNECTION_STRING` and `JWT_SECRET_KEY` are added to GitHub repository secrets.

### 3.6 Automated Pipeline Flow

```bash
# Create initial release (triggers deployment)
git tag v1.0.0
git push origin v1.0.0
```

**Complete Pipeline Sequence:**
```
git push tag v1.0.0
  └── GitHub Actions (deploy.yml)
        ├── 1. Checkout repository
        ├── 2. Setup .NET 10
        ├── 3. Restore dependencies
        ├── 4. Build Release
        ├── 5. Execute test suites
        ├── 6. Docker build (image + version tag + latest)
        ├── 7. Compress image → enterprise-api.tar.gz
        ├── 8. SCP → transfer tar.gz to Droplet via SSH
        ├── 9. SSH into Droplet:
        │     ├── docker load < enterprise-api.tar.gz
        │     ├── docker stop enterprise-api
        │     ├── docker rm enterprise-api
        │     ├── docker run -d --restart unless-stopped ...
        │     └── rm enterprise-api.tar.gz
        └── 10. Create GitHub Release with release notes
```

#### Post-Deploy Verification

```bash
# 1. Verify container is running
ssh root@YOUR_DROPLET_IP
docker ps
docker logs enterprise-api --tail 50

# 2. Health check endpoint
curl http://YOUR_DROPLET_IP:8080/health
# Expected response: {"status":"Healthy"}

# 3. Test API endpoint
curl http://YOUR_DROPLET_IP:8080/api/v1/...
```

#### Manual Rollback Procedure

If the new deployment fails and the previous container was stopped. To rollback:

```bash
ssh root@YOUR_DROPLET_IP

# View available images
docker images | grep enterprise-api

# Execute previous image version
docker stop enterprise-api || true
docker rm enterprise-api || true
docker run -d \
  --name enterprise-api \
  --restart unless-stopped \
  -p 8080:8080 \
  -e ASPNETCORE_ENVIRONMENT=Production \
  -e ConnectionStrings__DefaultConnection="YOUR_CONNECTION_STRING" \
  -e Jwt__SecretKey="YOUR_JWT_KEY" \
  enterprise-api:PREVIOUS_VERSION
```

> 💡 **Tip:** To eliminate deployment downtime in the future, consider using `docker compose` with blue/green deployment switching. For portfolio workloads, the current approach is fully sufficient.

---

## Phase 4 — Deploy Angular Frontend

> The `deploy.yml` workflow triggers on every `push` to the `main` branch. **No tag creation is required.** Before the initial push, confirm the following prerequisites:

| # | Requirement | How to Verify |
|---|---|---|
| ✅ 1 | Project created in Cloudflare Pages | [dash.cloudflare.com](https://dash.cloudflare.com) → Workers & Pages displays `angular-enterprise-app` |
| ✅ 2 | `CLOUDFLARE_API_TOKEN` configured in GitHub | GitHub → repo → Settings → Secrets → Actions |
| ✅ 3 | `CLOUDFLARE_ACCOUNT_ID` configured in GitHub | GitHub → repo → Settings → Secrets → Actions |

If any are missing, follow steps 4.1 through 4.3 in sequential order.

### 4.1 Create Project in Cloudflare Pages

#### Step A — Retrieve Account ID
1. Navigate to https://dash.cloudflare.com and sign in.
2. In the main dashboard, click on your account name in the left menu.
3. Locate the **Account ID** field in the right sidebar (or within **Overview**).
4. Copy and store it → configured as `CLOUDFLARE_ACCOUNT_ID` secret in GitHub.

#### Step B — Create API Token
1. Click your profile avatar (top-right) → **My Profile** → **API Tokens** tab.
2. Click **Create Token**.
3. Select the **"Cloudflare Pages"** template (or "Edit Cloudflare Workers" if Pages is unavailable).
4. In the **Permissions** section, verify inclusion of:
   - `Account` → `Cloudflare Pages` → **Edit**
5. Under **Account Resources**: select **Include → your account**.
6. Click **Continue to summary** → **Create Token**.
7. ⚠️ **Copy the token immediately** — Cloudflare displays it only once. This becomes the `CLOUDFLARE_API_TOKEN` secret in GitHub.

#### Step C — Create Pages Project
1. In Cloudflare dashboard → left navigation → **Workers & Pages**.
2. Click the blue **Create** button (top-right).
3. Select the **Pages** tab.
4. Choose **"Direct Upload"** (DO NOT select "Connect to Git" — deployment is driven by GitHub Actions).
5. In the **Project name** field, enter exactly: `angular-enterprise-app`
   > ⚠️ The project name must match `--project-name=angular-enterprise-app` specified in the workflow.
6. Click **Create project**.
7. Upload a placeholder `.html` file to activate the project (CI will overwrite it on first deployment).

```bash
# Alternative 100% CLI flow (bypassing web dashboard)
npm install -g wrangler
wrangler login
wrangler pages project create angular-enterprise-app
```

### 4.2 Configure Production API URL

Edit `src/environments/environment.prod.ts`:

```typescript
export const environment = {
  production: true,
  apiUrl: 'https://your-api.example.com/api'  // ← Real API URL on DigitalOcean
};
```

> ⚠️ **Important:** Commit this change **before** triggering automated deployment.

### 4.3 Configure Secrets in GitHub

```
GitHub → angular-enterprise-app → Settings → Secrets → Actions
```

| Secret | Value | Where to Obtain |
|---|---|---|
| `CLOUDFLARE_API_TOKEN` | Token with Pages edit permissions | Cloudflare Dashboard → API Tokens → Create |
| `CLOUDFLARE_ACCOUNT_ID` | Account identifier | Cloudflare Dashboard → Overview → Account ID |

**API Token Permissions:**
- Account: `Cloudflare Pages` → Edit
- Zone: Not required for Pages

### 4.4 Test Runner Configuration (Vitest)

The Angular project maintains two coexisting test runners:

| File Pattern | Test Runner | Command |
|---|---|---|
| `*.spec.ts` | Jasmine/Karma (Angular default) | `ng test` (local, with browser) |
| `*.test.ts` | Vitest (headless, CI-friendly) | `npx vitest run` |

CI executes Vitest. To ensure proper execution, the repository includes `vitest.config.ts` at root configured to:
- Match only `*.test.ts` files (ignoring Jasmine `*.spec.ts` files).
- Use `jsdom` environment to simulate browser DOM.
- Include the `--passWithNoTests` flag to prevent build failures when test suites are empty.

> ⚠️ **Gotcha:** When authoring new tests for Vitest, name them `*.test.ts`. Naming them `*.spec.ts` will cause Karma to detect them while Vitest ignores them.

### 4.5 Automated Deployment

The frontend deploys automatically on every push to `main`:

```bash
git add .
git commit -m "feat: configure production API URL"
git push origin main
```

**Automated Pipeline (2 workflows in parallel):**
```
Push to main
  ├── CI (ci.yml)     → type check → vitest → ng build → artifacts
  └── Deploy (deploy.yml) → npm ci → ng build → wrangler pages deploy → Live
```

Resulting URL: `https://angular-enterprise-app.pages.dev` (or your custom domain).

---

## Phase 5 — DNS and Networking

### 5.1 Configure Custom Domain

**For the API (DigitalOcean):**

```bash
# Update domain in app specification
doctl apps update YOUR_APP_ID --spec app-spec-with-domain.yml
```

Add to domain DNS:
```
CNAME  api.yourdomain.com  →  your-app.ondigitalocean.app
```

**For Frontend (Cloudflare Pages):**

1. Cloudflare Dashboard → Pages → your project → Custom Domains
2. Add `app.yourdomain.com`
3. DNS records are provisioned automatically when the domain is managed in Cloudflare

### 5.2 Configure CORS in the API

Ensure the API permits requests originating from the production frontend. In `appsettings.json` or environment variables:

```json
{
  "Cors": {
    "AllowedOrigins": [
      "https://app.yourdomain.com",
      "https://angular-enterprise-app.pages.dev"
    ]
  }
}
```

### 5.3 Verify HTTPS Enforcement

- **Cloudflare Pages:** HTTPS automatically enabled with managed certificates
- **DigitalOcean App Platform:** HTTPS automatically enabled via Let's Encrypt
- **Both:** Enforce automatic HTTPS redirection (enabled by default)

---

## Phase 6 — Production Security

### Mandatory Production Security Checklist

| # | Action | Status |
|---|---|---|
| 1 | Generate `Jwt__SecretKey` via `openssl rand -base64 48` | ☐ |
| 2 | Enforce strong PostgreSQL password (≥ 32 characters) | ☐ |
| 3 | Enforce SSL on PostgreSQL connection (`SSL Mode=Require`) | ☐ |
| 4 | Configure explicit `AllowedHosts` in appsettings (do not use `*`) | ☐ |
| 5 | Configure CORS with explicit allowed origins | ☐ |
| 6 | Verify `appsettings.Development.json` is excluded via `.gitignore` | ☐ |
| 7 | Enable Dependabot vulnerability alerts across all repositories | ☐ |
| 8 | Configure GitHub branch protection on `main` | ☐ |
| 9 | Dockerfile executes as non-root user (`appuser`) | ☐ |
| 10 | Secret variables configured as `type: SECRET` in App Platform | ☐ |

### Branch Protection Rules (All Repositories)

```
GitHub → Settings → Branches → Add rule
Branch: main
✅ Require a pull request before merging
✅ Require status checks to pass (CI)
✅ Require branches to be up to date
✅ Do not allow bypassing the above settings
```

### Secure Secrets Generation

```bash
# JWT Secret Key (minimum 32 characters)
openssl rand -base64 48
# Example: k7G9xP2mQ...

# PostgreSQL Password
openssl rand -base64 32
# Example: aB3dE5fG...
```

---

## Phase 7 — Monitoring and Observability

### 7.1 Structured Logging (Included)

The API includes Serilog with structured logging and correlation IDs. In production, configure an external log sink:

**Option A: DigitalOcean App Platform Logs** (included free)

```bash
# Stream logs in real time
doctl apps logs YOUR_APP_ID --type run --follow
```

**Option B: External Log Sink** (Seq, Datadog, etc.)

Add to `appsettings.json`:

```json
{
  "Serilog": {
    "WriteTo": [
      { "Name": "Console" },
      {
        "Name": "Seq",
        "Args": { "serverUrl": "https://your-seq-server.com" }
      }
    ]
  }
}
```

### 7.2 Health Checks

The API exposes `/health`. Configure external uptime monitoring:

| Service | Cost | URL |
|---|---|---|
| UptimeRobot | Free (50 monitors) | https://uptimerobot.com |
| Better Stack | Free (10 monitors) | https://betterstack.com |

Configure:
- **URL:** `https://api.yourdomain.com/health`
- **Interval:** 60 seconds
- **Alerts:** Email + Slack/Discord

### 7.3 Database Performance Monitoring

Execute queries from `postgresql-lab/10-monitoring`:

```sql
-- Top 10 slowest queries
SELECT LEFT(query, 80) AS query,
       calls,
       mean_exec_time::int AS avg_ms,
       total_exec_time::int AS total_ms
FROM pg_stat_statements
ORDER BY total_exec_time DESC
LIMIT 10;
```

In DigitalOcean Managed Database, these metrics are accessible via Dashboard → Insights.

---

## Phase 8 — Final Verification

### Post-Deploy Validation Checklist

```bash
# 1. API Health
curl -s https://api.yourdomain.com/health
# Expected: 200 OK

# 2. API Authentication flow
TOKEN=$(curl -s -X POST https://api.yourdomain.com/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@test.com","password":"password"}' | jq -r '.accessToken')

echo $TOKEN
# Expected: Valid JWT token

# 3. API Products endpoint (authenticated)
curl -s https://api.yourdomain.com/api/products \
  -H "Authorization: Bearer $TOKEN" | jq '.totalCount'
# Expected: Product count

# 4. Frontend loading
curl -s -o /dev/null -w "%{http_code}" https://app.yourdomain.com
# Expected: 200

# 5. Frontend → API connectivity
# Open https://app.yourdomain.com in browser
# Login → Dashboard → Verify data loads cleanly
```

### Complete Smoke Test Matrix

| Test | URL | Expected |
|---|---|---|
| API Health | `GET /health` | 200 |
| Login | `POST /api/auth/login` | 200 + JWT |
| Products list | `GET /api/products?page=1&pageSize=5` | 200 + PagedList |
| Frontend load | `GET /` | 200 + SPA |
| Frontend login | UI → Login form | Redirect to Dashboard |
| Frontend CRUD | UI → Products → Create | Product created |

---

## GitHub Secrets Reference

### Summary of Required Secrets by Repository

| Repo | Secret | Purpose |
|---|---|---|
| `dotnet-enterprise-api` | `DIGITALOCEAN_ACCESS_TOKEN` | Authentication with DigitalOcean CLI |
| `dotnet-enterprise-api` | `DIGITALOCEAN_REGISTRY` | Container registry name |
| `dotnet-enterprise-api` | `DIGITALOCEAN_APP_ID` | Application identifier in App Platform |
| `angular-enterprise-app` | `CLOUDFLARE_API_TOKEN` | Authentication with Cloudflare API |
| `angular-enterprise-app` | `CLOUDFLARE_ACCOUNT_ID` | Cloudflare account identifier |

### Production API Environment Variables

| Variable | Example | Type |
|---|---|---|
| `ASPNETCORE_ENVIRONMENT` | `Production` | Public |
| `ConnectionStrings__DefaultConnection` | `Host=...;SSL Mode=Require` | **SECRET** |
| `Jwt__SecretKey` | `(openssl rand -base64 48)` | **SECRET** |
| `Jwt__Issuer` | `EnterpriseApi` | Public |
| `Jwt__Audience` | `EnterpriseApi.Client` | Public |
| `Jwt__ExpiresMinutes` | `60` | Public |

---

## Troubleshooting

### API Cannot Connect to PostgreSQL

```bash
# Check connectivity from app
doctl apps logs YOUR_APP_ID --type run | grep "connection"

# Verify SSL is enabled in connection string
# Must include: SSL Mode=Require
```

**Root cause:** DigitalOcean Managed DB requires SSL. Append `SSL Mode=Require` to connection string.

### Frontend Cannot Connect to API (CORS)

```
Access to fetch at 'https://api...' from origin 'https://app...' has been blocked by CORS policy
```

**Resolution:** Verify the API has the frontend origin configured in CORS allowed origins.

### NuGet Package Not Found During Build

```
error NU1101: Unable to find package EricksonLopez.SharedKernel
```

**Root cause:** The package was recently pushed and NuGet.org has not finished indexing it (~5 minutes).

**Resolution:** Wait 5 minutes and re-run CI.

### Docker Build Fails in CI

```bash
# Verify Dockerfile is at expected path
ls src/EnterpriseApi.Api/Dockerfile

# Reproduce build locally
docker build -f src/EnterpriseApi.Api/Dockerfile .
```

### App Platform Deployment Fails with "app not found"

```bash
# Verify App ID
doctl apps list --format ID,DefaultIngress

# Update DIGITALOCEAN_APP_ID secret if it changed
```

### JWT Token Rejected in Production

**Root cause:** The `Jwt__SecretKey` in production differs from development configuration.

**Resolution:** Verify that the secret key configured in App Platform is correct and contains ≥ 32 characters.

---

## Complete Release Flow (Strict Order)

Due to inter-project dependencies (API depends on Dapper Extensions and Kernel; Dapper Extensions depends on Kernel), new releases must follow a **strict chronological sequence**:

1. Develop in `feature/*` branch
2. PR to `main` → CI executes test suite
3. Merge to `main`
   └── `angular-enterprise-app`: automated deployment to Cloudflare Pages

### Backend and Package Publication Sequence

1. **Step 1: Publish the Kernel** (`dotnet-shared-kernel`)
   - Create tag `vX.Y.Z` and push.
   - CI executes: `test → pack → NuGet publish → GitHub Release`.
   - ⏳ *Important: Wait ~5 minutes for NuGet.org to index the package before proceeding.*
2. **Step 2: Publish Extensions** (`dotnet-dapper-extensions`)
   - Ensure the project references the new upstream versions published in the prior wave.
   - Create tag `vX.Y.Z` and push.
   - CI publishes to NuGet.
   - ⏳ *Important: Wait ~5 minutes for NuGet.org indexing.*
3. **Step 3: Deploy the API** (`dotnet-enterprise-api`)
   - Ensure references point to the latest NuGet package versions.
   - Create tag `vX.Y.Z` and push.
   - CI executes: `test → Docker build → push to Registry → deploy to DO App Platform`.

> **Principle:** `main` is always deployable. Tags govern when a version is published, and respecting tag creation order guarantees CI does not fail due to missing NuGet package dependencies.

---

*Last updated: 2026-07-16*
