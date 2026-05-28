import json
import hashlib
import os
import datetime

DB_PATH = 'db.json'

def hash_password(password, salt=None):
    if not salt:
        salt = os.urandom(16).hex()
    pwd_bytes = password.encode('utf-8')
    salt_bytes = bytes.fromhex(salt)
    key = hashlib.pbkdf2_hmac('sha256', pwd_bytes, salt_bytes, 100000)
    return key.hex(), salt

def init_database():
    print("Initializing shop JSON-based database...")
    
    if os.path.exists(DB_PATH):
        try:
            with open(DB_PATH, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print("Database already exists. Checking default tables...")
        except Exception:
            data = {}
    else:
        data = {}

    # Initialize tables
    if 'users' not in data:
        data['users'] = []
    if 'sessions' not in data:
        data['sessions'] = []
    if 'orders' not in data:
        data['orders'] = []
    if 'messages' not in data:
        data['messages'] = []

    # Helper to check if user exists
    def user_exists(email):
        return any(u['email'] == email for u in data['users'])

    # Seed Admin
    admin_email = 'admin@navincuration.com'
    admin_pass = 'AdminCuration2026!'
    if not user_exists(admin_email):
        pwd_hash, salt = hash_password(admin_pass)
        data['users'].append({
            'id': 1,
            'email': admin_email,
            'password_hash': pwd_hash,
            'salt': salt,
            'role': 'admin',
            'created_at': datetime.datetime.utcnow().isoformat()
        })
        print(f"Created default Admin account: {admin_email}")

    # Seed Customer
    customer_email = 'customer@navincuration.com'
    customer_pass = 'CustomerPass2026!'
    if not user_exists(customer_email):
        pwd_hash, salt = hash_password(customer_pass)
        data['users'].append({
            'id': 2,
            'email': customer_email,
            'password_hash': pwd_hash,
            'salt': salt,
            'role': 'customer',
            'created_at': datetime.datetime.utcnow().isoformat()
        })
        print(f"Created default Customer account: {customer_email}")

    # Seed Orders
    if not data['orders']:
        data['orders'] = [
            {
                'id': 1,
                'user_id': None,
                'product_name': 'Silk Evening Gown',
                'customer_name': 'Alice Vance',
                'email': 'alice@example.com',
                'notes': 'Fitted size M, custom length',
                'total': 450.0,
                'status': 'Pending',
                'created_at': datetime.datetime.utcnow().isoformat()
            },
            {
                'id': 2,
                'user_id': None,
                'product_name': 'Modern Tuxedo',
                'customer_name': 'Robert Sterling',
                'email': 'robert@example.com',
                'notes': 'No custom requirements',
                'total': 299.0,
                'status': 'Processing',
                'created_at': datetime.datetime.utcnow().isoformat()
            },
            {
                'id': 3,
                'user_id': 2,
                'product_name': 'Junior Velvet Set',
                'customer_name': 'Customer Test',
                'email': 'customer@navincuration.com',
                'notes': 'Birthday gift wrapping',
                'total': 120.0,
                'status': 'Completed',
                'created_at': datetime.datetime.utcnow().isoformat()
            }
        ]
        print("Seeded sample orders.")

    # Seed Messages
    if not data['messages']:
        data['messages'] = [
            {
                'id': 1,
                'name': 'Jane Doe',
                'email': 'jane@example.com',
                'message': 'Hello, do you support bespoke tailoring for kids\' weddings?',
                'created_at': datetime.datetime.utcnow().isoformat()
            },
            {
                'id': 2,
                'name': 'Edward Jones',
                'email': 'edward@example.com',
                'message': 'Interested in bulk purchasing of the Raw Indigo Denim.',
                'created_at': datetime.datetime.utcnow().isoformat()
            }
        ]
        print("Seeded sample contact messages.")

    # Save to file
    with open(DB_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
        
    print("Database initialization successfully completed.")

if __name__ == '__main__':
    init_database()
