import hashlib

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.backends import default_backend


# ================= SHA 256 FUNCTION =================

def generate_sha256():
    message = input("Enter message to hash: ")

    hash_object = hashlib.sha256(message.encode())
    hash_value = hash_object.hexdigest()

    print("SHA-256 Hash:", hash_value)


# ================= DIGITAL SIGNATURE =================

private_key = None
public_key = None
signature_store = None
signed_message = None


def generate_keys():
    global private_key, public_key

    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
        backend=default_backend()
    )

    public_key = private_key.public_key()

    print("✅ Public and Private Keys Generated")


def sign_message():
    global signature_store, signed_message

    if private_key is None:
        print("❌ Generate keys first")
        return

    message = input("Enter message to sign: ")
    signed_message = message.encode()

    signature_store = private_key.sign(
        signed_message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    print("✅ Message Signed Successfully")


def verify_signature():
    global signature_store, signed_message

    if public_key is None or signature_store is None:
        print("❌ No signature found. Sign message first.")
        return

    try:
        public_key.verify(
            signature_store,
            signed_message,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        print("✅ Signature is VALID")

    except:
        print("❌ Signature is INVALID")


# ================= VEHICLE REGISTRATION =================

vehicles = {}


def register_vehicle():
    number_plate = input("Enter Number Plate: ")

    if number_plate in vehicles:
        print("❌ Vehicle already registered!")
        return

    owner = input("Enter Owner Name: ")
    model = input("Enter Vehicle Model: ")

    vehicles[number_plate] = {
        "owner": owner,
        "model": model
    }

    print("✅ Vehicle Registered Successfully")


def get_vehicle():
    number_plate = input("Enter Number Plate to search: ")

    if number_plate not in vehicles:
        print("❌ Vehicle Not Found")
        return

    print("Owner:", vehicles[number_plate]["owner"])
    print("Model:", vehicles[number_plate]["model"])


# ================= MENU LOOP =================

while True:

    print("\n====== Cryptography & Vehicle System ======")
    print("1. Generate SHA-256 Hash")
    print("2. Generate Public-Private Keys")
    print("3. Sign Message")
    print("4. Verify Signature")
    print("5. Register Vehicle")
    print("6. Retrieve Vehicle")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        generate_sha256()

    elif choice == "2":
        generate_keys()

    elif choice == "3":
        sign_message()

    elif choice == "4":
        verify_signature()

    elif choice == "5":
        register_vehicle()

    elif choice == "6":
        get_vehicle()

    elif choice == "7":
        print("Exiting Program...")
        break

    else:
        print("❌ Invalid Choice")