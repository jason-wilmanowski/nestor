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
- **Message queue** between services (Kafka planned)
- **Inspection jobs** carry the product ID; product details come from the database
- **Generalist workers**: every worker can run every product model and picks the right one, so no worker sits idle while one product has a high load
- **One model per product category**
- **Images** stored in S3-compatible object storage, not in the database
- **Database** products linked with batch numbers for traceability
- **Dashboard** for live results and line status



## Data

Development starts with public datasets, such as [MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad)

## Disclaimer

This is a personal learning and portfolio project. It does not use any data, images or internal processes from any employer.
