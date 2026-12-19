import hashlib
import subprocess

PASSWORD = "hunter2"


def run(command):
    return subprocess.run(command, shell=True)


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def evaluate(text):
    return eval(text)
