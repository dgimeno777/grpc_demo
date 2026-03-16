# GRPC Demo

## Setup
1. Create a virtual environment: `python3 -m venv .venv`
2. Activate the virtual environment: `source ./.venv/bin/activate`
3. Install the python requirements: `pip install -r requirements.txt`
4. Create the certificates: 
   1. `openssl genrsa -out ./certs/server.key 2048`
   2. `openssl req -new -x509 -sha256 -key ./certs/server.key -out ./certs/server.crt -days 365`
      - Country Name: `US`
      - State or Province Name: `Massachusetts`
      - Locality Name: `Cambridge`
      - Organization Name: leave blank
      - Organizational Unit Name: leave blank
      - Common Name: `localhost`
      - Email Address: leave blank
5. Generate the protos: `python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. ./protos/calculator.proto`

## Execution
1. In one terminal, activate the venv and start the grpc server: `python -m grpc_demo.server`
2. In another terminal, activate the venv and run a client request: `python -m grpc_demo.client`
