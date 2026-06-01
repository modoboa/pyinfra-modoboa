# pyinfra module to deploy modoboa instance

This module deploys [Modoboa](https://github.com/modoboa/modoboa)

## deploy.py file

It can be used from the Python code in your deploy.py file:
```python
from pyinfra_modoboa import deploy_modoboa

deploy_modoboa()
```

It can also be used to deploy modoboa with an ad-hoc command like this:
```
pyinfra --ssh-user toor -- modoboa.example.org pyinfra_modoboa.deploy_modoboa email=admin@modoboa.example.org domains='["example.org", "www.example.org", "modoboa.example.org"]'
```

Can be use an alternative of the [Modoboa-Installer](https://github.com/modoboa/modoboa-installer/)
