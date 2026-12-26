# Project Name Nestor

Automated visual quality inspection for manufacturing: detecting defective parts and tracing every decision back to batch, station and nest.

> **Status:** Planning phase. The core architecture is defined; implementation has not started yet.

## The Problem

Manual visual inspection in production is slow, tiring and error-prone. A missed defect can reach the customer; an unnecessary rejection costs money. On top of that, every decision needs to be traceable later: which part, from which batch, in which nest, inspected when and how.

## Goal

A system that:

- inspects images of parts using anomaly detection and decides **OK / NOK**
- processes parts sequentially like a production line: a part only moves on once its result is known
- stores every inspection result with full traceability (batch, part, station, nest, model version)
- shows results and line status in a live dashboard

The model will never be 100% accurate. The system is designed as an assistance system that handles uncertainty instead of hiding it.

## Architecture

### Services

| Service | Responsibility |
| --- | --- |
| **Keycloak** | Authentication and account management (OpenID Connect) |
| **Line Gateway** | WebSocket connections to the machine clients, request validation, image intake, forwarding jobs to the workers, routing results back |
| **Inspection Worker** | Runs the inspection, applies the threshold, stores the result, replies to the gateway, publishes events via the outbox relay. Scales horizontally |
| **Dashboard Backend** | Live feed, replay of stored batches, management of product categories, batches and models |

The machine PC at a production line is a **client**, not part of the system. It sends inspection requests to the Line Gateway.

### Inspection Flow

1. The machine client authenticates once with Keycloak and opens a WebSocket connection to the Line Gateway.
2. For each part, the client sends the image and part details.
3. The Line Gateway validates the request, stores the image in object storage and puts a job with the image path into RabbitMQ.
4. A worker takes the job, loads the image and the active model of the product category, and decides OK / NOK based on the threshold.
5. The worker stores the inspection result and an outbox entry in one database transaction, then replies to the gateway.
6. The gateway sends the result back to the machine client, so production can continue.
7. The outbox relay publishes the event to RabbitMQ Streams, from where the dashboard receives it live.

### Decisions

- **Microservices**, each major component in its own Docker container
- **Central worker pool** for all inspection stations instead of separate inference per station, so new stations and products can be added without new hardware
- **Generalist workers**: every worker can run every product model and picks the right one, so no worker sits idle while one product has a high load
- **RabbitMQ as the single message broker**, for both the synchronous inspection path (request/reply with load balancing across workers) and asynchronous events. RabbitMQ Streams carry the live feed
- **Authentication** with Keycloak: users and machine clients get a signed token once; services validate tokens locally without calling Keycloak for every request. Machine clients use the OAuth client credentials flow
- **Event reliability:** results and their events are kept consistent with the transactional outbox pattern. The outbox relay runs inside the worker service
- **Images** stored in S3-compatible object storage, not in the database. Services use the standard S3 API, so the storage backend can be swapped
- **Two PostgreSQL instances:** one for inspection data, one for Keycloak
- **Logging and monitoring** handled by external services

### Models

- **One model per product category**
- Models are trained with **Anomalib**, exported as **ONNX** and run with ONNX Runtime in the workers
- A trained model is **immutable**. Retraining creates a new version instead of overwriting the old one
- Each model package is stored in object storage; each product category points to its **active model**, which can be switched in the dashboard
- Each model version records which images it was trained on
- Suitable images (reviewed cases, confirmed NOK parts, a sample of OK parts) are copied into a separate **training data store** before the retention rules apply

## Database Schema

| Table | Purpose |
| --- | --- |
| `ml_model.py` | Trained model versions per product category: type, version, artifact path, threshold, creation date |
| `product_category` | Product categories and their active model |
| `batch` | Production batches: category, planned quantity, status, start and end time |
| `part` | Individual parts: batch, serial number |
| `inspection` | Every inspection of a part: model used, station, nest, score, result (OK / NOK / review), image path, timestamp |
| `outbox` | Events waiting to be published to RabbitMQ |

OK / NOK counts per batch are not stored; they are calculated from the inspections. All IDs are UUIDs, all timestamps are stored in UTC.

## Data Retention

Retention periods are configurable. Default policy:

| Data | Rule |
| --- | --- |
| Metadata (database) | Kept permanently |
| OK images | Deleted after 2 months |
| NOK images | Kept in object storage for 6 months, then moved to cheap cold storage, deleted after a configurable period (e.g. 3 years) |

## Dashboard

- **Live view (main feature):** choose which running instances to follow and watch their results live, streamed from RabbitMQ Streams
- **Replay:** re-run batches stored in the database (not live)
- **Management:** create, start and stop batches, manage product categories and switch the active model

## Tech Stack

| Area | Choice |
| --- | --- |
| Language | Python |
| Backend services | FastAPI |
| Frontend | Angular |
| Authentication | Keycloak |
| Message broker | RabbitMQ (incl. RabbitMQ Streams) |
| Database | PostgreSQL |
| Object storage | S3-compatible, SeaweedFS |
| ML | Anomalib |
| Model format | ONNX |
| Containers | Docker |

## Open Questions

- Anomaly detection model and first product categories, decided once the core system is built and tested

## Data

Development starts with public datasets, such as [MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad) 
It does not use any data, images or internal processes from any employer.

## License

[MIT](LICENSE)
