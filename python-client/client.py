import os
import grpc
import user_pb2
import user_pb2_grpc

def run():
    target = os.environ.get('GRPC_SERVER', 'localhost:50051')
    with grpc.insecure_channel(target) as channel:
        stub = user_pb2_grpc.UserServiceStub(channel)
        print("Mengirim request ke Go Server menggunakan Python...")
        response = stub.GetUserProfile(
            user_pb2.UserRequest(user_id=1),
            wait_for_ready=True,
            timeout=15
        )
        print(f"Respon dari Server -> Nama: {response.name}, Email: {response.email}, Telepon: {response.phone}")

if __name__ == '__main__':
    run()