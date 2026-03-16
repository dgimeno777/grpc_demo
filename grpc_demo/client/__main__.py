import grpc
from protos import calculator_pb2
from protos import calculator_pb2_grpc
from grpc_demo.constants import SERVER_CRT_PATH

def run(num1, num2):
    with SERVER_CRT_PATH.open('rb') as f:
        trusted_certs = f.read()

    # 2. Create the channel credentials
    credentials = grpc.ssl_channel_credentials(root_certificates=trusted_certs)
    with grpc.secure_channel(
        target='localhost:50051',
        credentials=credentials
    ) as channel:
        stub = calculator_pb2_grpc.CalculatorStub(channel)
        response = stub.Add(calculator_pb2.AddRequest(num1=num1, num2=num2))
    print(f"Result: {response.result}")

if __name__ == '__main__':
    # Get user Input
    num1 = 4 #int(input("Please input num1: "))
    num2 = 6 #int(input("Please input num2: "))
    run(num1, num2)
