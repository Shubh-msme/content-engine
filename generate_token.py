import webbrowser
import urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler
from config import LINKEDIN_CLIENT_ID

REDIRECT_URI = "http://localhost:8000"

auth_url = (
    f"https://www.linkedin.com/oauth/v2/authorization"
    f"?response_type=code"
    f"&client_id={LINKEDIN_CLIENT_ID}"
    f"&redirect_uri={urllib.parse.quote(REDIRECT_URI, safe='')}"
    f"&scope=openid%20profile%20email%20w_member_social"
)

print("\nOpening browser for test account approval...")
print("\nIf browser doesn't open, manually copy this URL to Browser 2:")
print(auth_url)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Extract code from the redirect URL
        if "code=" in self.path:
            code = self.path.split("code=")[1].split("&")[0]
            print(f"\n✅ Authorization code received!")
            print(f"\nYour code: {code}")
            print("\nCopy this code and paste it here in the terminal.")
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Success! You can close this tab now.")
        else:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b"Error: No code found.")

    def log_message(self, format, *args):
        pass  # Suppress server logs

print("\nWaiting for LinkedIn to redirect...")
print("(Open the URL above in Browser 2 and click Allow)")

server = HTTPServer(("localhost", 8000), Handler)
server.handle_request()

