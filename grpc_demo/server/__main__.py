import grpc
import logging
from concurrent import futures
from protos import (
    calculator_pb2,
    calculator_pb2_grpc
)
from grpc_demo.constants import SERVER_CRT_PATH, SERVER_KEY_PATH

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class CalculatorServicer(calculator_pb2_grpc.CalculatorServicer):
    def Add(self, request, context):
        logger.info(f"CalculatorServicer Add: {request}")
        result = request.num1 + request.num2
        return calculator_pb2.AddResponse(result=result)

def serve():
    # Load your certificate and private key
    with SERVER_KEY_PATH.open('rb') as f:
        private_key = f.read()
    with SERVER_CRT_PATH.open('rb') as f:
        certificate_chain = f.read()

    # Create server credentials
    server_credentials = grpc.ssl_server_credentials(
        ((private_key, certificate_chain),)
    )

    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    calculator_pb2_grpc.add_CalculatorServicer_to_server(CalculatorServicer(), server)

    # Use add_secure_port instead of add_insecure_port
    server.add_secure_port('[::]:50051', server_credentials)

    print("Server started on secure port 50051")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()
