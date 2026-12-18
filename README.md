# Project Name Nestor

Automated visual quality inspection for manufacturing: detecting defective parts and tracing every decision back to batch, station and nest.

> **Status:** Planning phase. Architecture and tech stack are being designed. No runnable code yet.

## The Problem

Manual visual inspection in production is slow, tiring and error-prone. A missed defect can reach the customer; an unnecessary rejection costs money. On top of that, every decision needs to be traceable later: which part, from which batch, in which nest, inspected when and how.

## Goal

A system that:

- inspects images of parts using anomaly detection and decides **OK / NOK**
- processes parts sequentially like a production line: a part only moves on once its result is known
- stores every inspection result with full traceability (batch, part, station, nest, model version)
- shows results and line status in a live dashboard

The model will never be 100% accurate. The system is designed as an assistance system that handles uncertainty instead of hiding it.

## Planned Architecture

The architecture is still in progress. Decisions made so far:

- **Microservices**, each major component in its own Docker container
- **Central worker pool** for all inspection stations instead of separate inference per station, so new stations and products can be added without new hardware
- **RabbitMQ as the single message broker**, for both the synchronous inspection path (request/reply with load balancing across workers) and asynchronous events
- **Inspection jobs** carry the product ID; product details come from the database
- **Generalist workers**: every worker can run every product model and picks the right one, so no worker sits idle while one product has a high load
- **One model per product category**
- **Models** trained with Anomalib, exported as ONNX and run with ONNX Runtime in the workers
- **Images** stored in S3-compatible object storage, not in the database. Services use the standard S3 API, so the storage backend can be swapped
- **Database:** PostgreSQL, products linked with batch numbers for traceability
- **Event reliability:** results and their events are kept consistent with the transactional outbox pattern, so no event is lost if a service fails after writing to the database
- **Logging and monitoring** handled by external services
- **Dashboard** for live results and line status

## Dashboard

- **Live view (main feature):** choose which running instances to follow and watch their results live, streamed from RabbitMQ Streams
- **Replay:** re-run batches stored in the database (not live)
- **Frontend:** Angular

## Tech Stack

| Area | Choice |
| --- | --- |
| Language | Python |
| Backend services | FastAPI |
| Frontend | Angular |
| Message broker | RabbitMQ (incl. RabbitMQ Streams for the live feed) |
| Database | PostgreSQL |
| Object storage | SeaweedFS |
| ML | Anomalib |
| Model format | ONNX |
| Containers | Docker |

## Open Questions

- Service boundaries: which components become their own services
- Database schema and data retention
- How images enter the system
- Model storage and versioning

## Data

Development starts with public datasets, such as [MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad) 
It does not use any data, images or internal processes from any employer.

## License

[MIT](LICENSE)
