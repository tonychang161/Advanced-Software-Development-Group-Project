from django import template

register = template.Library()

@register.filter
def endswith(value, arg):
    """Returns True if the value ends with the argument"""
    return value.lower().endswith(arg.lower())

@register.filter
def filename_from_path(value):
    return value.split('/')[-1]