from ray.serve import Application
from .deployment_1 import Deployment as Deployment1


def deployment_1_app(args: dict[str, str]) -> Application:
    return Deployment1.bind(args)