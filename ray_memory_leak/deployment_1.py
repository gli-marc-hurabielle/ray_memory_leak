import asyncio
import os
from ray import serve
from starlette.requests import Request
import numpy as np
from logging import getLogger

logger = getLogger("ray.serve.deployment_1")


@serve.deployment(route_prefix="/deployment_1")
class Deployment:
    def __init__(self, config: dict[str, str]):
        self._counter = 0
        pass

    # Called by Serve to check the replica's health.
    def check_health(self):
        if self._counter > 100:
            raise RuntimeError("uh-oh, we are unhleathy.")

    # TODO: use RayServeConfig rather than this temporary hack
    # when RayServeConfig is available
    # https://github.com/ray-project/ray/issues/46422
    @serve.multiplexed(
        max_num_models_per_replica=int(
            os.environ.get("MODELS_PER_REPLICA", 50)
        )
    )
    async def get_model(self, path: str):
        await asyncio.sleep(0.5)
        return np.random.rand(10, 60)

    async def __call__(
        self, raw_request: Request
    ):
        body = await raw_request.body()
        model_id = serve.get_multiplexed_model_id()
        model = await self.get_model(model_id)

        await asyncio.sleep(1)
        self._counter += 1
        logger.info(f"Request count: {self._counter}")
        return model
