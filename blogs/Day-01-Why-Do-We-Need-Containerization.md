# Docker from Zero — Day 01: Why Do We Need Containerization?

By Amar

The first thing I wanted to understand before learning Docker was why we need containerization at all.

## Let's start with VMs

Imagine one powerful laptop. We can create multiple virtual machines inside it, each with its own guest OS and allocated RAM and storage. It behaves like a separate computer.

![My VM diagram](../Day-01-Containerization/diagrams/virtual-machines.png)

But when we have many VMs, each with its own OS, the resources needed can increase.

## What if I share just my code?

Suppose I write Python code on my laptop using NumPy, Pandas and Boto3. My application is working perfectly.

I share the code with another person. It may not work on their laptop. Why? Because some dependencies may be missing.

So instead of moving only the code, why not package the code with everything it needs to run?

This is the idea behind containerization. We create an image containing the application, runtime and dependencies. If we run that image in a compatible environment, we get a container.

![Code plus dependencies](../Day-01-Containerization/diagrams/code-and-dependencies.png)

## Monolithic and microservices

Let's take two familiar examples, just for understanding.

Imagine Swiggy's food, dine-in, Genie and Instamart features deployed together as one application. If an issue in dine-in requires redeploying the whole application, other features may be affected. This is a monolithic example.

Now imagine Paytm's bus, recharge, metro and train features deployed as separate services. If the bus service has a problem, we could fix it independently. Other services may continue working if they don't depend on it. This is a microservices example.

![Architecture comparison](../Day-01-Containerization/diagrams/monolith-vs-microservices.png)

These are imaginary architectures for familiar features, not statements about either company's actual systems.

## Containers compared with VMs

Containers share the host OS kernel, so they are generally lighter than VMs. Images help with portability. Individual containers are easier to create and replace, though managing many of them may be more complex.

VMs have separate guest kernels, which generally gives them a stronger isolation boundary. Both have their own use cases.

![VMs versus containers](../Day-01-Containerization/diagrams/containers-vs-vms.png)

## What makes Docker useful to me?

Docker is a tool for turning this packaging idea into something practical. Instead of preparing Python and its libraries from scratch in every environment, a compatible Docker image can be reused. Containers generally consume fewer resources and start more quickly than complete VMs, and I can create multiple instances from the same image if the application needs them.

I also came across the names Podman, LXC and LXD in the reference article. For now, Docker is the one I'm focusing on.

That is what I understood from my first day. I don't want to just remember what Docker means. I want to understand why it is needed first.

Next day: Docker architecture.

If you want to revise, my [Day 01 interview questions](../Day-01-Containerization/interview-questions.md) include the trainer's first reading questions.

Learning reference: Frontline Media Docker course and [Shaik Mustafa's Docker Introduction & Architecture](https://docker77.hashnode.dev/docker-introduction-architecture). Diagrams and examples are based on my own notes.
