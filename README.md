# 🔐 PRNG CLI Generator (Python)

Generador de números pseudoaletorios (PRGN) desde la línea de comandos, construido en Python utilizando librerías estándar seguras para criptografía.

Permite generar:

- Bytes aleatorios.
- Enteros dentro de un rango.
- UUIDs

## Tecnologías utilizadas

- Python 3
- argparse
- secrets
- uuid
- base64

## Instalación

1. Crear entorno virtual:
python3 -m venv venv
source venv/bin/activate

## 🧪 Uso

### Generar bytes leatorios

python main.py --type int  --min 10 --max 50

### Generar UUID

python main.py --type uuid

## 🔐 Seguridad

Este proyecto utiliza el módulo 'secrets', adecuado para aplicaciones criptográficas.
No se utiliza 'random', ya que no es seguro para este propósito.

## Aprendizajes

- Uso de entornos virtuales.
- Generación de herramientas CLI.
- Generación segura de datos aleatorios.
- Organización modular del código.

## 👩🏻‍💻 Autor
Melissa Prieto