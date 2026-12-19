"""Project-level error handlers that render the custom error templates."""
from django.contrib import messages
from django.http import HttpResponseServerError
from django.shortcuts import redirect, render
from django.template import loader
from django.urls.exceptions import Resolver404


def permission_denied(request, exception=None):
    """403: the visitor is signed in but not allowed to do this."""
    return render(request, "403.html", status=403)


def page_not_found(request, exception=None):
    """
    404: a missing page or a missing record.

    An address that matches no URL pattern sends the visitor back to the
    shop with a short message, so they never reach a dead end. A record that
    does not exist (an unknown product or order) keeps the 404 status and
    error page.
    """
    if isinstance(exception, Resolver404):
        messages.info(
            request,
            "That page does not exist. We have returned you to the shop.",
        )
        return redirect("/")
    return render(request, "404.html", status=404)


def server_error(request):
    """
    500: something failed on our side.

    The template is rendered without context processors so that this page
    still works when the database or the session store is the thing
    failing.
    """
    return HttpResponseServerError(loader.render_to_string("500.html"))
