from setuptools import find_namespace_packages, setup

from netbox_prometheus_display.version import VERSION

setup(
    name="netbox-prometheus-display",
    version=VERSION,
    author="Eric Krichbaum",
    author_email="eric@telic.us",
    description="Netbox Plugin to show Prometheus device state in Netbox.",
    url="https://github.com/",
    license="GNU GENERAL PUBLIC LICENSE",
    install_requires=[],
    packages=find_namespace_packages(include=["netbox_prometheus_display", "netbox_prometheus_display.*"]),
    include_package_data=True,
)
