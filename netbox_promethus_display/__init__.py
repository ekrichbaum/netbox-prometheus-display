try:
    from extras.plugins import PluginConfig
except ImportError:
    # Dummy so install of wheel works without Netbox.
    class PluginConfig:
        pass


from .version import VERSION


class NetboxPrometheusDisplayConfig(PluginConfig):
    """
    This class defines attributes for the NetBox Prometheus Display plugin.
    """

    # Plugin package name
    name = "netbox_prometheus_display"

    # Human-friendly name and description
    verbose_name = "Prometheus Display"
    description = "Plugin to show Prometheus status in Netbox"

    # Plugin version
    version = VERSION

    # Plugin author
    author = "Eric Krichbaum"
    author_email = "eric@telic.us"

    # Configuration parameters that MUST be defined by the user (if any)
    required_settings = ["prometheus_host", "prometheus_base_url"]

    # Default configuration parameter values, if not set by the user
    default_settings = {
        "prometheus_host_overrides": [],
        "prometheus_port": 9090,
        "prometheus_base_url_overrides": [],
    }

    # Base URL path. If not set, the plugin name will be used.
    base_url = "prometheus"

    # Caching config
    caching_config = {}


config = NetboxPrometheusDisplayConfig  # pylint: disable=invalid-name
