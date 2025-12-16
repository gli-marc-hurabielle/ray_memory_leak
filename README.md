# Ray memory leak

This is a Docker Compose project that aims to reproduce a memory leak in the Ray head node.

It deploys a single Ray Serve application with model multiplexing enabled. In addition, we intentionally trigger health-check failures to generate events and restarts within the cluster.

Over time, the `ray serve controller` process exhibits a memory leak.

## Usage

- Run `just compose` if you have **Just** installed, or inspect the commands defined in the `Justfile`.

This will:
- Start a Ray cluster with 1 head node and 5 worker nodes
- Launch a k6 load test against the cluster

**You can git checkout `f40187b22ebf9778d556eb14051bbaecc5c1b723` (first commit) to try with ray 2.9.3**
