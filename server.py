import http.server
import json
import urllib.parse
import os
import hashlib
import datetime
import threading
import re

PORT = 8000
DB_PATH = 'db.json'
db_lock = threading.Lock()

# ----------------- DB HELPERS -----------------

def get_db():
    with db_lock:
        if not os.path.exists(DB_PATH):
            return {"users": [], "sessions": [], "orders": [], "messages": []}
        try:
            with open(DB_PATH, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return {"users": [], "sessions": [], "orders": [], "messages": []}

def save_db(db):
    with db_lock:
        with open(DB_PATH, 'w', encoding='utf-8') as f:
            json.dump(db, f, indent=4)

def hash_password(password, salt=None):
    if not salt:
        salt = os.urandom(16).hex()
    pwd_bytes = password.encode('utf-8')
    salt_bytes = bytes.fromhex(salt)
    key = hashlib.pbkdf2_hmac('sha256', pwd_bytes, salt_bytes, 100000)
    return key.hex(), salt

# ----------------- SESSION HELPER -----------------

def parse_cookies(cookie_header):
    cookies = {}
    if cookie_header:
        for c in cookie_header.split(';'):
            parts = c.split('=', 1)
            if len(parts) == 2:
                cookies[parts[0].strip()] = parts[1].strip()
    return cookies

def get_current_user(handler):
    cookie_header = handler.headers.get('Cookie')
    cookies = parse_cookies(cookie_header)
    session_id = cookies.get('session_id')
    
    if not session_id:
        return None
        
    db = get_db()
    now = datetime.datetime.utcnow().isoformat()
    
    # Clean up expired sessions
    valid_sessions = []
    current_session = None
    for s in db['sessions']:
        if s['expires_at'] > now:
            valid_sessions.append(s)
            if s['session_id'] == session_id:
                current_session = s
        else:
            pass # Expired
            
    if len(valid_sessions) != len(db['sessions']):
        db['sessions'] = valid_sessions
        save_db(db)
        
    if not current_session:
        return None
        
    user = next((u for u in db['users'] if u['id'] == current_session['user_id']), None)
    return user

# ----------------- REQUEST HANDLER -----------------

class LuxuryShopHandler(http.server.BaseHTTPRequestHandler):
    
    def log_message(self, format, *args):
        # Silence default standard logger output for cleaner terminal console logs
        print(f"[SERVER] {format % args}")

    def send_security_headers(self, content_type="text/html; charset=utf-8"):
        self.send_header('Content-Type', content_type)
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('X-Frame-Options', 'SAMEORIGIN')
        self.send_header('X-XSS-Protection', '1; mode=block')
        
        # Content Security Policy (CSP)
        csp = (
            "default-src 'self' https://fonts.googleapis.com https://fonts.gstatic.com https://cdn.tailwindcss.com https://lh3.googleusercontent.com; "
            "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
            "script-src 'self' 'unsafe-inline' https://cdn.tailwindcss.com; "
            "img-src 'self' data: https://lh3.googleusercontent.com; "
            "frame-ancestors 'self';"
        )
        self.send_header('Content-Security-Policy', csp)

    def write_json_response(self, code, data):
        self.send_response(code)
        self.send_security_headers("application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode('utf-8'))

    def do_GET(self):
        url = urllib.parse.urlparse(self.path)
        path = url.path

        # 1. API Endpoints
        if path == '/api/me':
            user = get_current_user(self)
            if not user:
                return self.write_json_response(200, {"authenticated": False})
                
            db = get_db()
            user_orders = [o for o in db['orders'] if o['user_id'] == user['id']]
            
            return self.write_json_response(200, {
                "authenticated": True,
                "user": {
                    "id": user['id'],
                    "email": user['email'],
                    "role": user['role']
                },
                "orders": user_orders
            })

        elif path == '/api/admin/orders':
            user = get_current_user(self)
            if not user or user['role'] != 'admin':
                return self.write_json_response(403, {"error": "Access Denied: Admin authorization required."})
            
            db = get_db()
            return self.write_json_response(200, db['orders'])

        elif path == '/api/admin/messages':
            user = get_current_user(self)
            if not user or user['role'] != 'admin':
                return self.write_json_response(403, {"error": "Access Denied: Admin authorization required."})
            
            db = get_db()
            return self.write_json_response(200, db['messages'])

        elif path == '/api/admin/stats':
            user = get_current_user(self)
            if not user or user['role'] != 'admin':
                return self.write_json_response(403, {"error": "Access Denied: Admin authorization required."})
            
            db = get_db()
            orders = db['orders']
            
            total_orders = len(orders)
            total_revenue = sum(o['total'] for o in orders if o['status'] != 'Cancelled')
            
            # Product breakdown
            products = {}
            for o in orders:
                name = o['product_name']
                products[name] = products.get(name, 0) + 1
            top_products = sorted(products.items(), key=lambda x: x[1], reverse=True)
            
            # Messages count
            total_messages = len(db['messages'])
            
            return self.write_json_response(200, {
                "total_orders": total_orders,
                "total_revenue": total_revenue,
                "total_messages": total_messages,
                "top_products": top_products[:4]
            })

        # 2. Static File Routing
        target_file = None
        if path == '/' or path == '/index.html':
            target_file = 'index.html'
        elif path == '/admin' or path == '/admin.html':
            target_file = 'admin.html'
        elif path == '/DESIGN.md':
            target_file = 'DESIGN.md'
        elif path == '/screen.png':
            target_file = 'screen.png'

        if target_file and os.path.exists(target_file):
            content_type = "text/html; charset=utf-8"
            if target_file.endswith('.png'):
                content_type = "image/png"
            elif target_file.endswith('.md'):
                content_type = "text/markdown; charset=utf-8"

            self.send_response(200)
            self.send_security_headers(content_type)
            self.end_headers()
            
            with open(target_file, 'rb') as f:
                self.wfile.write(f.read())
            return
            
        # File not found
        self.send_response(404)
        self.send_security_headers()
        self.end_headers()
        self.wfile.write(b"<h1>404 Not Found</h1><p>The requested luxury resource was not found.</p>")

    def do_POST(self):
        url = urllib.parse.urlparse(self.path)
        path = url.path

        # Read JSON body safely
        content_length = int(self.headers.get('Content-Length', 0))
        if content_length > 2 * 1024 * 1024:  # Max 2MB limit
            return self.write_json_response(413, {"error": "Payload too large."})

        body = self.rfile.read(content_length).decode('utf-8')
        try:
            data = json.loads(body) if body else {}
        except Exception:
            return self.write_json_response(400, {"error": "Invalid JSON format."})

        # 1. API - Register
        if path == '/api/register':
            email = data.get('email', '').strip().lower()
            password = data.get('password', '')

            # Validation
            if not email or not password:
                return self.write_json_response(400, {"error": "Email and password are required."})
            
            if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
                return self.write_json_response(400, {"error": "Invalid email address format."})
                
            if len(password) < 8:
                return self.write_json_response(400, {"error": "Password must be at least 8 characters long."})

            db = get_db()
            if any(u['email'] == email for u in db['users']):
                return self.write_json_response(400, {"error": "An account with this email address already exists."})

            pwd_hash, salt = hash_password(password)
            user_id = len(db['users']) + 1
            db['users'].append({
                "id": user_id,
                "email": email,
                "password_hash": pwd_hash,
                "salt": salt,
                "role": "customer",
                "created_at": datetime.datetime.utcnow().isoformat()
            })
            save_db(db)
            return self.write_json_response(201, {"success": True, "message": "Account successfully created."})

        # 2. API - Login
        elif path == '/api/login':
            email = data.get('email', '').strip().lower()
            password = data.get('password', '')

            if not email or not password:
                return self.write_json_response(400, {"error": "Email and password are required."})

            db = get_db()
            user = next((u for u in db['users'] if u['email'] == email), None)
            
            if not user:
                return self.write_json_response(400, {"error": "Invalid email or password."})

            chk_hash, _ = hash_password(password, user['salt'])
            if chk_hash != user['password_hash']:
                return self.write_json_response(400, {"error": "Invalid email or password."})

            # Create session
            session_id = os.urandom(32).hex()
            expires_at = (datetime.datetime.utcnow() + datetime.timedelta(hours=1)).isoformat()
            
            db['sessions'].append({
                "session_id": session_id,
                "user_id": user['id'],
                "expires_at": expires_at
            })
            save_db(db)

            # Set Cookie with safe attributes
            self.send_response(200)
            self.send_security_headers("application/json")
            self.send_header('Set-Cookie', f"session_id={session_id}; Path=/; HttpOnly; SameSite=Lax; Max-Age=3600;")
            self.end_headers()
            
            self.wfile.write(json.dumps({
                "success": True,
                "user": {
                    "id": user['id'],
                    "email": user['email'],
                    "role": user['role']
                }
            }).encode('utf-8'))
            return

        # 3. API - Logout
        elif path == '/api/logout':
            cookie_header = self.headers.get('Cookie')
            cookies = parse_cookies(cookie_header)
            session_id = cookies.get('session_id')

            if session_id:
                db = get_db()
                db['sessions'] = [s for s in db['sessions'] if s['session_id'] != session_id]
                save_db(db)

            # Clear Cookie
            self.send_response(200)
            self.send_security_headers("application/json")
            self.send_header('Set-Cookie', "session_id=; Path=/; HttpOnly; SameSite=Lax; Max-Age=0;")
            self.end_headers()
            self.wfile.write(json.dumps({"success": True}).encode('utf-8'))
            return

        # 4. API - Order Placement
        elif path == '/api/order':
            user = get_current_user(self)
            
            product_name = data.get('product_name', '').strip()
            customer_name = data.get('customer_name', '').strip()
            email = data.get('email', '').strip().lower()
            notes = data.get('notes', '').strip()
            total = data.get('total', 0.0)

            if not product_name or not customer_name or not email:
                return self.write_json_response(400, {"error": "Product name, customer name, and email are required."})

            if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
                return self.write_json_response(400, {"error": "Invalid email address format."})

            db = get_db()
            order_id = len(db['orders']) + 1
            
            db['orders'].append({
                "id": order_id,
                "user_id": user['id'] if user else None,
                "product_name": product_name,
                "customer_name": customer_name,
                "email": email,
                "notes": notes,
                "total": float(total),
                "status": "Pending",
                "created_at": datetime.datetime.utcnow().isoformat()
            })
            save_db(db)
            return self.write_json_response(201, {"success": True, "message": "Order successfully created."})

        # 5. API - Contact form submission
        elif path == '/api/contact':
            name = data.get('name', '').strip()
            email = data.get('email', '').strip().lower()
            message = data.get('message', '').strip()

            if not name or not email or not message:
                return self.write_json_response(400, {"error": "Name, email, and message are required."})

            if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
                return self.write_json_response(400, {"error": "Invalid email address format."})

            db = get_db()
            msg_id = len(db['messages']) + 1
            db['messages'].append({
                "id": msg_id,
                "name": name,
                "email": email,
                "message": message,
                "created_at": datetime.datetime.utcnow().isoformat()
            })
            save_db(db)
            return self.write_json_response(201, {"success": True, "message": "Message successfully recorded."})

        # 6. API - Admin Order Update
        elif path == '/api/admin/orders/update':
            user = get_current_user(self)
            if not user or user['role'] != 'admin':
                return self.write_json_response(403, {"error": "Access Denied: Admin authorization required."})

            order_id = data.get('order_id')
            new_status = data.get('status', '').strip()

            if not order_id or not new_status:
                return self.write_json_response(400, {"error": "Order ID and status are required."})

            db = get_db()
            order = next((o for o in db['orders'] if o['id'] == int(order_id)), None)
            if not order:
                return self.write_json_response(404, {"error": "Order not found."})

            order['status'] = new_status
            save_db(db)
            return self.write_json_response(200, {"success": True, "message": f"Order status updated to {new_status}."})

        # Endpoint not found
        return self.write_json_response(404, {"error": "Endpoint not found."})

# ----------------- RUN SERVER -----------------

def run_server():
    server_address = ('127.0.0.1', PORT)
    httpd = http.server.HTTPServer(server_address, LuxuryShopHandler)
    print(f"Secure full-stack server running on http://127.0.0.1:{PORT}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        httpd.server_close()
        print("Server stopped.")

if __name__ == '__main__':
    run_server()
