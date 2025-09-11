import re

from netbox.plugins import PluginTemplateExtension  # pylint: disable=import-error

from . import promstatus

class PrometheusDisplayStatus(PluginTemplateExtension):
    def __init__(self, context):
        super().__init__(context)
        self.settings = self.context["settings"].PLUGINS_CONFIG["netbox_prometheus_display"]
        self.hostname = self.context["object"].name or ""  # name can be None.
        self.prometheus_host = self.get_prometheus_host()
        self.prometheus_port = self.settings["prometheus_port"]
        self.prometheus_base_url = self.get_prometheus_base_url()

    def get_prometheus_host(self):
        """Uses settings and potential overrides to determine the Prometheus host."""
        for regex, prometheus_host in self.settings["prometheus_host_overrides"]:
            if re.search(regex, self.hostname):
                return prometheus_host
        return self.settings["prometheus_host"]

    def get_prometheus_base_url(self):
        """Uses settings and potential overrides to determine the Prometheus url."""
        for regex, prometheus_base_url in self.settings["prometheus_base_url_overrides"]:
            if re.search(regex, self.hostname):
                return prometheus_base_url
        return self.settings["prometheus_base_url"]

    def buttons(self):
        """Adds an extra button at the top of the bage."""
        return self.render(
            "device_prometheus_buttons.html",
            extra_context={"prometheus_base_url": self.prometheus_base_url},
        )

    def right_page(self):
        """Adds a status table to the page."""
        extra_context = {
            "prometheus_base_url": self.prometheus_base_url,
        }
        try:
            extra_context["prometheus"] = promstatus.hoststatus(
                self.hostname,
                self.prometheus_host,
                self.prometheus_port,
            )
        except Exception:  # pylint: disable=broad-except
            # Be very defensive so that broken Prometheus doesn't break Netbox.
            pass
        return self.render("device_prometheus_box.html", extra_context=extra_context)


class PrometheusStatusDevice(PrometheusDisplayStatus):
    models = ("dcim.device", )


class PrometheusStatusVM(PrometheusDisplayStatus):
    models = ("virtualization.virtualmachine", )

template_extensions = [  # pylint: disable=invalid-name
    PrometheusStatusDevice,
    PrometheusStatusVM,
]
