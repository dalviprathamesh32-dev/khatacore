from pwdlib import PasswordHash

hashing_algo = PasswordHash.recommended()

def hash_password (password : str) -> str:
    hashed_password = hashing_algo.hash(password)
    return hashed_password

def verify_password (password : str , hashed_password : str) -> bool:
    bool = hashing_algo.verify(password , hashed_password)
    return bool

