### Without Docker
```bash
pip3 install fastapi uvicorn
uvicorn main:app --reload
```

### With Docker
```bash
docker build -t password-generator .
docker run -p 8000:8000 password-generator
```

### With Kubernetes
```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
minikube service password-generator
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Frontend UI |
| `/generate-password` | GET | Generate a password |

## Query Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `length` | int | 12 | Password length |
| `include_numbers` | bool | True | Include numbers |
| `include_symbols` | bool | True | Include symbols |
| `include_uppercase`| bool| True | Include uppercase |

## Example
GET /generate-password?length=16&include_symbols=false
Response:
```json
{"password": "aB3kLmXpQr2YwZ"}
```

## Docker Hub
docker pull plu5014/password-generator