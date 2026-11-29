LANCommand - UNTESTED AT THE MOMENT USE WITH CARE

Self-hosted home-lab server inventory and SSH access portal.

Features
Password-protected web interface
Terminal-inspired interface
Numbered server inventory
Private LAN IP validation
SSH command generation
SSH key authentication workflow
Docker / Portainer deployment
Non-root container execution
Read-only application filesystem
CSRF protection
Requirements
Docker
Docker Compose or Portainer
A LAN-connected Docker host
HTTPS reverse proxy
SSH enabled on enrolled servers
Installation
Clone the repository.
Copy .env.example to .env.
Generate a random application secret.
Generate a Werkzeug password hash.
Add your servers to config/servers.json.
Configure HTTPS through your LAN reverse proxy.
Deploy the Docker Compose stack.
Password hash generation

Run:

bash
python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash(input('Password: ')))"


Place the resulting hash in ADMIN_PASSWORD_HASH.

Generate a secret with:

bash
python -c "import secrets; print(secrets.token_hex(32))"

Network security
Do not forward port 8765 from your router.
Restrict access to the application using your LAN firewall.
Restrict reverse-proxy access to authorized LAN clients.
Do not expose SSH to the public internet.
Use SSH keys rather than password-based SSH authentication.
Verify SSH host fingerprints before connecting.
Server enrollment

Servers must be explicitly entered in config/servers.json.

The application does not scan networks or automatically discover devices.

SSH access

LANCommand generates SSH commands for enrolled servers. Execute them using an authorized SSH client.

The application does not store SSH private keys or proxy SSH sessions.

License

MIT License.
