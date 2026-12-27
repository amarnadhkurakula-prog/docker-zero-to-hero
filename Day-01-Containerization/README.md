# Day 01 — Containerization

Today I tried to understand why containerization is needed before learning Docker itself.

## 1. Virtual machines (VMs)

Imagine a laptop or a physical server with CPU, RAM and storage. Using virtualization, we can create multiple virtual machines inside it. Each VM behaves like a separate computer with its own guest OS and allocated resources.

![Virtual machines inside a physical machine](diagrams/virtual-machines.png)

Since every VM needs its own operating system, running many VMs can require more resources. If allocated memory is not fully used, resources may be underutilized.

## 2. Why do we need containerization?

Suppose I write Python code on my laptop and my application uses NumPy, Pandas and Boto3.

On my laptop the application works, but if I send only the code to another laptop, it may not work. Why? Because the required dependencies might not be installed there.

Instead of sending only the code, we can package the code, runtime and dependencies together. This is the idea of containerization.

![Code with and without dependencies](diagrams/code-and-dependencies.png)

- The package is called an **image**.
- When we create and run an instance of an image, we get a **container**.
- Docker is one of the tools used to do this.

The receiving computer still needs a compatible container environment.

## 3. Monolithic architecture

Let's take a Swiggy-like application as an example. It may have food, dine-in, Genie and Instamart features.

Imagine all of them are part of one deployable application. If there is a bug in the dine-in part, fixing and redeploying the application may affect other features too.

## 4. Microservices architecture

Let's take a Paytm-like application with bus, recharge, metro and train features.

Imagine each feature is a separate, independently deployable service. If the bus service has an issue, we can fix that service separately. Other services may continue working if they do not depend on the affected service.

![Monolithic and microservices examples](diagrams/monolith-vs-microservices.png)

These are examples to understand architecture, not claims about how either company actually runs its software.

| | Monolithic | Microservices |
| --- | --- | --- |
| Deployment | Features deployed together | Services deployed separately |
| Advantage | Simpler to deploy and manage initially | A service can be changed or scaled independently |
| Disadvantage | Changes or failures may impact other features | More services to manage; dependencies between services may cause issues |

A monolith is defined by how the application is deployed, not by the number of servers or databases. Both architectures can use Docker.

## 5. Containerized applications vs VM applications

![VM and container architecture](diagrams/containers-vs-vms.png)

| Concept | Containerized applications | Virtual machine applications |
| --- | --- | --- |
| Resource utilization | Share the host OS kernel and are generally lighter and faster to start | Each VM has its own guest OS |
| Portability | Designed to run using a compatible image and environment | VM portability depends on the virtualization setup |
| Management | Small, reusable units can be easier to create and replace | Each guest OS and VM needs management |
| Security | Shared kernel means isolation needs careful configuration | Separate guest kernels generally provide a stronger isolation boundary |

VM and container security also depend on configuration. There is no fixed minimum RAM requirement for all VMs.

## 6. Why Docker helps

Docker is the platform I'm using to turn a packaged application into reusable images and containers.

| Benefit | My understanding |
| --- | --- |
| Consistency | Use the same image in compatible development and test environments, rather than reinstalling the dependencies separately. |
| Resource efficiency | Containers use a shared kernel instead of a separate guest kernel for every application. |
| Faster startup | A container usually starts faster than booting a complete VM, although application startup time still depends on the app. |
| Scaling | If several instances are needed, the same image can be used to create more containers; actual scaling needs adequate resources and configuration. |

An image is a read-only template; a container is an isolated instance with its own writable layer. Multiple containers can use the same image.

A few names I encountered while reviewing the trainer's article: Docker, Podman, LXC and LXD. These are related container technologies with different purposes. I am focusing on Docker for this course, not comparing these tools in depth.

## What I understood

VMs provide virtual computers. Containerization packages applications so they can run consistently with their dependencies in compatible environments.

Revision: [key takeaways](key-takeaways.md) · [trainer's interview questions](interview-questions.md).

Next: [Day 02 — Docker architecture](../Day-02-Docker-Architecture/).

Reading reference for the review additions: [Shaik Mustafa — Docker Introduction & Architecture](https://docker77.hashnode.dev/docker-introduction-architecture).
