FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir grpcio grpcio-tools

COPY user.proto .
RUN python -m grpc_tools.protoc --proto_path=. --python_out=. --grpc_python_out=. user.proto

COPY python-client/client.py .
CMD ["python", "client.py"]