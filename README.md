# Programming for IoT Applications — Labs

Laboratory exercises and progressive microservices implementation for the **Programming for IoT Applications** course at **Politecnico di Torino (PoliTo)**.

This repository tracks the step-by-step development of an end-to-end IoT ecosystem—starting from Object-Oriented Programming (OOP) fundamentals and local JSON data management, and scaling up to a distributed architecture featuring RESTful adaptors, MQTT/REST device connectors, post-processing services, and a user interface.

---

## System Architecture Roadmap

Across the six laboratory sessions, individual modules are built and integrated into a unified IoT platform:

* **Catalog & REST Adaptor** *(Lab 1, Lab 2)* — Central registry tracking devices, services, and measurement types.
* **Device Connectors** *(Lab 3, Lab 4)* — Edge connectors bridging physical/simulated sensors and actuators via REST and MQTT protocols.
* **Post-Processing & External Services** *(Lab 4)* — Data analytics, threshold evaluation, and rule-based automation.
* **User Interface** *(Lab 6)* — Dashboard and control interface interacting with the platform catalog and services.

---

## Repository Structure

```text
programming-for-iot-labs/
├── Exercises/                  # Preliminary OOP & file-handling practice exercises
└── Labs/
    └── Lab1/                   # OOP Fundamentals, JSON Catalog & Rule Engine
        └── Material/
            └── Solution_lab1/
                ├── catalog.json
                ├── exercise01.py
                └── exercise02.py
