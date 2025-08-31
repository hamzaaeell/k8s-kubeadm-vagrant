# Online Boutique - Local Docker Compose Setup

This setup allows you to run the entire Online Boutique microservices application locally using Docker Compose, without needing Kubernetes.

## Prerequisites

- Docker Desktop installed and running
- At least 4GB of available RAM
- Docker Compose (included with Docker Desktop)

## Quick Start

1. **Start the application:**
   ```bash
   ./run-local.sh
   ```

2. **Access the application:**
   - Open your browser and go to: http://localhost:8080
   - The frontend should load showing the Online Boutique store

3. **Stop the application:**
   ```bash
   ./stop-local.sh
   ```

## Services and Ports

| Service | Port | Type | Description |
|---------|------|------|-------------|
| Frontend | 8080 | HTTP | Web interface |
| Product Catalog | 3550 | gRPC | Product information |
| Currency Service | 7000 | gRPC | Currency conversion |
| Cart Service | 7070 | gRPC | Shopping cart |
| Recommendation | 8080 | gRPC | Product recommendations |
| Shipping Service | 50052 | gRPC | Shipping calculations |
| Checkout Service | 5050 | gRPC | Order processing |
| Payment Service | 50051 | gRPC | Payment processing |
| Email Service | 5000 | gRPC | Email notifications |
| Ad Service | 9555 | gRPC | Advertisement service |
| Redis | 6379 | TCP | Cart data storage |

## Manual Commands

### Build and start all services:
```bash
docker-compose up --build -d
```

### View logs for all services:
```bash
docker-compose logs -f
```

### View logs for a specific service:
```bash
docker-compose logs -f frontend
```

### Stop all services:
```bash
docker-compose down
```

### Restart a specific service:
```bash
docker-compose restart cartservice
```

### Check service status:
```bash
docker-compose ps
```

## Troubleshooting

### Services not starting
- Check Docker Desktop is running
- Ensure you have enough available memory (4GB+)
- Check logs: `docker-compose logs -f`

### Port conflicts
If you have port conflicts, you can modify the ports in `docker-compose.yml`. Change the left side of the port mapping (e.g., `8080:8080` to `8081:8080`).

### Build failures
- Ensure you're in the project root directory
- Try rebuilding: `docker-compose build --no-cache`
- Check individual service logs for specific errors

### Frontend not loading
- Wait a few minutes for all services to start
- Check that all backend services are running: `docker-compose ps`
- Verify no port conflicts on 8080

## Development

### Rebuilding a single service
```bash
docker-compose build [service-name]
docker-compose up -d [service-name]
```

### Accessing service containers
```bash
docker-compose exec [service-name] /bin/sh
```

### Monitoring resource usage
```bash
docker stats
```

## Architecture

The application consists of 11 microservices:
- **Frontend** (Go) - Web UI
- **Cart Service** (C#) - Shopping cart with Redis
- **Product Catalog** (Go) - Product information
- **Currency Service** (Node.js) - Currency conversion
- **Payment Service** (Node.js) - Payment processing
- **Shipping Service** (Go) - Shipping cost calculation
- **Email Service** (Python) - Order confirmation emails
- **Checkout Service** (Go) - Order orchestration
- **Recommendation Service** (Python) - Product recommendations
- **Ad Service** (Java) - Contextual advertisements
- **Load Generator** (Python) - Traffic simulation

All services communicate via gRPC except the frontend which serves HTTP.