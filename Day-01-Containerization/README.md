# Day 01 — Containerization

This module introduces virtual machines, containerization, application architecture and the benefits of Docker.

## 1. Virtual machines (VMs)

A physical computer has CPU, RAM and storage. Virtualization allows multiple virtual machines to run on the same physical computer. Each VM behaves like a separate computer with its own guest operating system and allocated resources.

![Virtual machines inside a physical machine](diagrams/virtual-machines.png)

Running several VMs can require more resources because each VM runs its own operating system.

## 2. Why do we need containerization?

Consider a Python application that uses NumPy, Pandas and Boto3. It runs correctly on one laptop, but sharing only the code with another laptop may not work if Python or the required libraries are missing.

Containerization packages the application, runtime and dependencies together so the application can run consistently in a compatible environment.

![Code with and without dependencies](diagrams/code-and-dependencies.png)

- **Image:** The reusable package containing the application and its dependencies.
- **Container:** An instance created from an image.
- **Docker:** A platform used to build images and run containers.

## 3. Monolithic architecture

Consider a food-delivery application with food, dine-in, delivery and grocery features. If all features are deployed as one application, it is a monolith. A change to one feature may require redeploying the whole application.

## 4. Microservices architecture

Consider a payments application with bus booking, recharge, metro and train features. If these features are separate, independently deployable services, a change to bus booking can be deployed separately from the other services.

![Monolithic and microservices examples](diagrams/monolith-vs-microservices.png)

The familiar company examples in the diagram are illustrative, not descriptions of their actual systems.

| Aspect | Monolithic | Microservices |
| --- | --- | --- |
| Deployment | Features deployed together | Services deployed separately |
| Advantage | Simpler initial management | Services can be updated independently |
| Limitation | One change may require redeploying the whole application | More services to manage |

## 5. Containers vs virtual machines

![VM and container architecture](diagrams/containers-vs-vms.png)

| Aspect | Containers | Virtual machines |
| --- | --- | --- |
| Operating system | Share the host kernel | Each VM has a guest OS |
| Resource utilization | Generally lightweight | Each guest OS uses resources |
| Portability | Reuse images in compatible environments | Depends on the VM environment |
| Startup | Generally quicker | Boots a guest OS |
| Security | Process isolation on a shared kernel | Separate guest kernels |

Both require appropriate security configuration.

## 6. Benefits of Docker

- Consistency: package the application with its dependencies.
- Resource efficiency: run containers without a separate guest OS for each application.
- Faster startup: containers usually start faster than complete VMs.
- Reusability: create multiple containers from the same image.

## Revision

- [Key takeaways](key-takeaways.md)
- [Interview questions](interview-questions.md)

Next: [Day 02 — Docker architecture](../Day-02-Docker-Architecture/).

Reference: [Docker Introduction & Architecture — Shaik Mustafa](https://docker77.hashnode.dev/docker-introduction-architecture).
