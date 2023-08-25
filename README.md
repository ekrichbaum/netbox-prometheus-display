# netbox-prometheus-display
Read data from prometheus API to display status within Netbox
Plugin to show Prometheus host and service status in NetBox on the device and VM page.

![Preview](docs/images/preview.png)

## Installation

Add the plugin to your `PLUGINS` list in `configuration.py` and configure at
least the `prometheus_host` and `prometheus_base_url` options in `PLUGINS_CONFIG`:

```python
PLUGINS = [
    "netbox_prometheus_display",
]

PLUGINS_CONFIG = {
    "netbox_prometheus_display": {
        "prometheus_host": "prometheus.example.com",
        "prometheus_base_url": "https://prometheus.example.com/prometheus/cgi-bin/",
    },
}
```

Optional options are `prometheus_port` (defaults to 9090)
`prometheus_host_overrides` and `prometheus_base_url_overrides` (both default to an
empty list) that take tuples of `(regex, override)` to use a different
Prometheus host or Prometheus URL for a subset of hosts. The regexes are applied in
order, with the first match being used.

Example:

```python
PLUGINS_CONFIG = {
    "netbox_prometheus_display": {
        ...
        "prometheus_host_overrides": [
            (r"^(some|other)host$", "prometheus-special.example.com"),
        ],
        "prometheus_base_url_overrides": [
            (r"^(some|other)host$", "https://prometheus-special.example.com/prometheus/cgi-bin/"),
        ],
    },
}
```
