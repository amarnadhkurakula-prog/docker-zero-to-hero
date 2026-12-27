# Why Do We Need Containerization?

By Amar

An application may work on one computer but fail on another because the required runtime or libraries are missing. Containerization addresses this problem by packaging the application and its dependencies.

## Virtual machines

Virtualization allows multiple virtual machines to run on one physical computer. Each VM has its own guest operating system.

![Virtual machines](../Day-01-Containerization/diagrams/virtual-machines.png)

## Code and dependencies

Consider a Python application that uses NumPy, Pandas and Boto3. Sharing only the code does not guarantee that it will run on another computer. Packaging the required runtime and libraries helps provide a consistent environment.

![Code and dependencies](../Day-01-Containerization/diagrams/code-and-dependencies.png)

## Application architecture

A monolithic application deploys its features together. Microservices allow individual services to be deployed separately.

![Architecture comparison](../Day-01-Containerization/diagrams/monolith-vs-microservices.png)

The company examples are illustrative.

Containers share a host kernel and are generally lighter than virtual machines, which have separate guest operating systems.

![VMs and containers](../Day-01-Containerization/diagrams/containers-vs-vms.png)

Continue to the [full containerization module](../Day-01-Containerization/) and [interview questions](../Day-01-Containerization/interview-questions.md).

Reference: [Docker Introduction & Architecture — Shaik Mustafa](https://docker77.hashnode.dev/docker-introduction-architecture).
