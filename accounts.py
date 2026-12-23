import hashlib, secrets, sqlite3, time, json, os
from contextlib import contextmanager

@contextmanager
def database():
    db=sqlite3.connect(os.getenv('TWIGGY_DB','twiggy.sqlite'))
    try:
        with db:
            db.execute('CREATE TABLE IF NOT EXISTS accounts(name TEXT PRIMARY KEY, salt BLOB, verifier BLOB, state TEXT)')
            db.execute('CREATE TABLE IF NOT EXISTS sessions(digest BLOB PRIMARY KEY, name TEXT, expires INTEGER)')
            db.execute('BEGIN IMMEDIATE')
            yield db
    finally:
        db.close()

def digest(token):
    return hashlib.sha256(token.encode()).digest()

def authenticate(name,password,state=None):
    name=name.strip().lower()
    if not 3<=len(name)<=64 or not 10<=len(password)<=256:
        raise ValueError('Use 3–64 characters for username and 10–256 for password')
    with database() as db:
        row=db.execute('SELECT salt, verifier FROM accounts WHERE name=?',(name,)).fetchone()
        salt=row[0] if row else secrets.token_bytes(16)
        key=hashlib.scrypt(password.encode(),salt=salt,n=32768,r=8,p=3,maxmem=67108864)
        if state is not None:
            if row:raise ValueError('Username unavailable')
            db.execute('INSERT INTO accounts VALUES(?,?,?,?)',(name,salt,key,json.dumps(state)))
        elif not row or not secrets.compare_digest(key,row[1]):
            raise ValueError('Invalid credentials')
        token=secrets.token_urlsafe()
        db.execute('DELETE FROM sessions WHERE expires<=?',(time.time(),))
        db.execute('INSERT INTO sessions VALUES(?,?,?)',(digest(token),name,time.time()+86400))
        return token

def owner(db,token):
    row=db.execute('SELECT name FROM sessions WHERE digest=? AND expires>?',(digest(token),time.time())).fetchone()
    return row[0] if row else None

def valid(token):
    with database() as db:return bool(owner(db,token))

def access(token,fn):
    with database() as db:
        name=owner(db,token)
        if not name:raise ValueError('Sign in again')
        state=json.loads(db.execute('SELECT state FROM accounts WHERE name=?',(name,)).fetchone()[0])
        result=fn(state)
        db.execute('UPDATE accounts SET state=? WHERE name=?',(json.dumps(state),name))
        return result
