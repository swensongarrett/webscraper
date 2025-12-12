# Web Scraper with VPN

A simple Playwright-based web scraper that routes all traffic through a VPN using Docker.

## Features

- Uses Playwright for Python to automate browser interactions
- Routes all traffic through a VPN container (using gluetun)
- Simple setup with Docker Compose

## Prerequisites

- Docker and Docker Compose installed
- VPN credentials (supports multiple providers via gluetun)

## Setup

1. **Copy the environment file:**
   ```bash
   cp .env.example .env
   ```

2. **Edit `.env` and add your NordVPN Service Credentials:**
   ```
   VPN_USER=your_service_username
   VPN_PASSWORD=your_service_password
   ```
   
   **IMPORTANT - You need Service Credentials, not your regular login:**
   
   NordVPN requires **Service Credentials** for manual/API setups (like gluetun). These are different from your regular account email/password:
   
   1. Log into your Nord Account at [https://my.nordaccount.com/dashboard/nordvpn/](https://my.nordaccount.com/dashboard/nordvpn/)
   2. Navigate to the **'NordVPN'** section under **'Services'**
   3. Scroll to **'Manual Setup'** and click on **'Set up NordVPN manually'**
   4. After verifying your email, you'll receive **service credentials** (username and password)
   5. Use these service credentials in your `.env` file (NOT your regular account email/password)
   
   **Note:** Even if you logged in via Google/OAuth, you can still get service credentials from the dashboard.

3. **The setup is already configured for NordVPN!**
   
   The `docker-compose.yml` is pre-configured to use NordVPN. If you want to use a different provider or custom OpenVPN config, see the comments in `docker-compose.yml` for alternative configurations.

## Usage

### Run with Docker Compose (VPN enabled)

```bash
docker-compose up --build
```

This will:
1. Start the VPN container and establish connection
2. Run the scraper with all traffic routed through the VPN

### Run locally (without VPN)

If you want to test the script locally without Docker:

**Note:** If you're using Python 3.13, you may encounter compatibility issues. It's recommended to either:
- Use Docker (recommended)
- Use a virtual environment with Python 3.11

```bash
# Using Python 3.11 (recommended for local testing)
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
python scraper.py
```

## Customization

### Change the target URL

Edit `scraper.py` and modify the `url` variable:

```python
url = "https://privacy.net/analyzer/#accordion"
```

### Modify browser behavior

Edit `scraper.py` to change browser settings:
- `headless=False` - Show browser window (for local testing)
- `headless=True` - Run without GUI (for Docker)

## VPN Providers

This setup is configured for **NordVPN** by default, but [gluetun](https://github.com/qmcgaw/gluetun) supports many VPN providers including:
- NordVPN (currently configured)
- Private Internet Access (PIA)
- ExpressVPN
- Surfshark
- And many more...

To switch providers, edit `docker-compose.yml` and change the `VPN_SERVICE_PROVIDER` environment variable. See the [gluetun wiki](https://github.com/qmcgaw/gluetun/wiki) for configuration options for your provider.

### Understanding Protocols vs Providers

- **Protocol** = The technical method used (OpenVPN, WireGuard, IKEv2, etc.)
- **Provider** = The VPN service company (NordVPN, PIA, ExpressVPN, etc.)

When using a provider like NordVPN through gluetun, you don't need to worry about protocols - gluetun handles that automatically. You just need your account credentials.

## Notes

- The scraper runs in headless mode when using Docker (no GUI available)
- All network traffic from the scraper container is routed through the VPN container
- The VPN container must be running and connected before the scraper will work

