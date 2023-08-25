from urllib.request import urlopen

import json
from types import SimpleNamespace as Namespace

def hoststatus(hostname: str, prometheus_host: str, prometheus_port: int):
    """Fetches status from Prometheus about hostname."""

    url=("http://%s:%d/api/v1/query?query=probe_success{netbox_name=\"%s\"}" % (prometheus_host, prometheus_port,hostname))
    response = urlopen(url)
    data = json.loads(response.read(), object_hook=lambda d: Namespace(**d))

    retval = data.data.result[0].metric
    setattr(retval, "status", int(data.data.result[0].value[1]))
    return retval
