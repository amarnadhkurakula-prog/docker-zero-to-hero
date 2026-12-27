# Docker from Zero - Day 01: Why Do We Need Docker?

By Amar

When I started learning Docker, words like containerization,
images and containers sounded complicated.

Instead of memorizing definitions, I wanted to understand
one simple question: Why does Docker exist?

## It works on my machine!

Imagine that I develop a Python application on my laptop.

It requires Python, NumPy and Pandas. Everything works
perfectly on my machine.

Now I send the code to my friend.

He tries to run it, but the application fails.

Why?

Maybe Python is missing. Maybe the required libraries are
not installed. Or maybe he is using different versions.

The same code does not always mean the same environment.

## What if we package everything together?

Instead of sharing only our application code, what if we
package the code together with its runtime and dependencies?

That is the basic idea behind containerization.

Docker helps us build these packages and run applications
from them.

## Understanding images and containers

An image is like a template.

It contains the application and the files required to run it.

A container is an instance created from that image.

    Image -> Run -> Container

We can use one image to create multiple containers, each
with its own isolated process environment.

## Are containers virtual machines?

Not exactly.

A virtual machine behaves like an independent computer
with its own guest operating system.

Containers share the host operating system kernel while
keeping their application processes isolated.

This generally makes containers more lightweight.

However, containers can also run inside virtual machines.

## My first Docker command

After installing Docker Desktop on my Windows laptop,
I executed my first Docker command:

    docker run hello-world

Docker downloaded an image, created a container and
displayed a message:

    Hello from Docker!

That simple message helped me connect the theory I had
learned with something happening on my own laptop.

## What I learned today

- Docker helps solve environment consistency problems.
- An image and a container are different things.
- Multiple containers can use the same image.
- Containers and virtual machines can coexist.
- Docker is useful for both monoliths and microservices.

## What's next?

In Day 02, I will explore Docker architecture and understand
what happens behind the scenes when we execute docker run.

This series is not about pretending to be an expert.

It is about learning one concept at a time and sharing that
understanding with someone who is also starting from scratch.

Learning together, growing together.

Learning reference: Frontline Media Docker course and
Docker documentation, supplemented by personal practice.
