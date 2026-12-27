# Day 01 - Containerization Fundamentals

## 1. Why do we need Docker?

Imagine a developer creates a Python application.

The application requires:

- Python
- NumPy
- Pandas

It works on the developer's laptop but fails on another
computer because the dependencies are missing.

This is an environment consistency problem.

## 2. What is containerization?

Containerization is the process of packaging an application
along with its required runtime and dependencies into an image.

```mermaid
flowchart LR
    A[Application Code] --> C[Container Image]
    B[Runtime and Dependencies] --> C
    C --> D[Running Container]
```

## 3. What is Docker?

Docker is a platform that helps us build images and run
applications inside isolated containers.

## 4. Image vs Container

An image is a reusable application package.

A container is an instance created from that image.

```mermaid
flowchart TD
    A[Single Docker Image] --> B[Container 1]
    A --> C[Container 2]
    A --> D[Container 3]
```

Multiple containers can be created from the same image.

## 5. Virtual Machine vs Container

| Virtual Machine | Container |
| --- | --- |
| Own guest OS kernel | Shares host OS kernel |
| Generally heavier | Generally lightweight |
| Virtualizes hardware | Isolates processes |
| Typically slower startup | Typically faster startup |

Containers can run on virtual machines.

## 6. Monolith vs Microservices

A monolith combines application functionality into one
deployable application.

Microservices divide functionality into smaller services
that can be independently deployed.

```mermaid
flowchart TD
    A[Monolithic Application] --> B[Recharge]
    A --> C[Payments]
    A --> D[Ticket Booking]
```

Docker can run both monolithic applications and microservices.

## 7. Benefits of Docker

- Consistent application environments
- Reusable images
- Application isolation
- Portability across compatible platforms
- Simpler deployment workflows

## Practice

Continue with [Hands-on](hands-on.md).

## Revision

Review the [Key takeaways](key-takeaways.md).
