from django import template  # pylint: disable=import-error

register = template.Library()  # pylint: disable=invalid-name


@register.filter(is_safe=True)
def prometheus_status_color(value: int):
    local_colors = {1: "success", 0: "danger"}
    return local_colors.get(value, "default")


@register.filter(is_safe=True)
def prometheus_status_string(value: int):
    strings = {1: "OK", 0: "CRIT"}
    return strings.get(value, "NO DATA")
