import importlib.resources

from pyinfra import host
from pyinfra.facts.files import FindFiles
from pyinfra.operations import apt, files, systemd, server

def deploy_modoboa(
    email="", domains=[], **pyinfra_args
):
    """Deploy or update modoboa instance"""
    pass