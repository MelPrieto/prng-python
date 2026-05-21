import secrets
import uuid
import base64

def prng(type, size=16, min_val=None, max_val=None, encoding='hex'):
    
    if type == 'bytes':
        data = secrets.token_bytes(size)

        if encoding == 'hex':
            return data.hex()
        elif encoding == 'base64':
            return base64.b64encode(data).decode()
        else:
            raise ValueError("Encoding no soportado")

    elif type == 'int':
        if min_val is None or max_val is None:
            raise ValueError("Debes proporcionar min y max")

        return secrets.randbelow(max_val - min_val + 1) + min_val

    elif type == 'uuid':
        return str(uuid.uuid4())

    else:
        raise ValueError("Tipo no válido")