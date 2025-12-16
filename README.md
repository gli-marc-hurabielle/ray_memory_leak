# Ray memory leak

This is a docker compose project, that try to replicate memory leak in ray-head.
We are deploying a single model multiplexing ray serve applications. We are also doing healthcheck failure in order to create some even / restart in the cluster.
As the time goes `ray serve controller` will leak.

## usage

* `just compose` if you have justFile installed or just check the commands in `JustFile`

it will start a 5 worker 1 head ray cluster, and start k6 load test on the cluster.
