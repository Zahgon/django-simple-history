from collections.abc import Sequence
from typing import Any

from django import http
from django.apps import apps as django_apps
from django.conf import settings
from django.contrib import admin
from django.contrib.admin import helpers
from django.contrib.admin.utils import unquote
from django.contrib.admin.views.main import PAGE_VAR
from django.contrib.auth import get_permission_codename, get_user_model
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db.models import QuerySet
from django.shortcuts import get_object_or_404, render
from django.urls import re_path, reverse
from django.utils.encoding import force_str
from django.utils.html import mark_safe
from django.utils.text import capfirst
from django.utils.translation import gettext as _

from .manager import HistoricalQuerySet, HistoryManager
from .models import HistoricalChanges
from .template_utils import HistoricalRecordContextHelper
from .utils import get_history_manager_for_model, get_history_model_for_model

SIMPLE_HISTORY_EDIT = getattr(settings, "SIMPLE_HISTORY_EDIT", False)


class SimpleHistoryAdmin(admin.ModelAdmin):
    history_list_display = []

    object_history_template = "simple_history/object_history.html"
    object_history_list_template = "simple_history/object_history_list.html"
    object_history_form_template = "simple_history/object_history_form.html"
    history_list_per_page = 100

    def get_urls(self):
        """Returns the additional urls used by the Reversion admin."""
        pass

    def history_view(self, request, object_id, extra_context=None):
        """The 'history' admin view for this model."""
        pass

    def get_history_queryset(
        self, request, history_manager: HistoryManager, pk_name: str, object_id: Any
    ) -> QuerySet:
        """
        Return a ``QuerySet`` of all historical records that should be listed in the
        ``object_history_list_template`` template.
        This is used by ``history_view()``.

        :param request:
        :param history_manager:
        :param pk_name: The name of the original model's primary key field.
        :param object_id: The primary key of the object whose history is listed.
        """
        pass

    def get_history_list_display(self, request) -> Sequence[str]:
        """
        Return a sequence containing the names of additional fields to be displayed on
        the object history page. These can either be fields or properties on the model
        or the history model, or methods on the admin class.
        """
        pass

    def get_historical_record_context_helper(
        self, request, historical_record: HistoricalChanges
    ) -> HistoricalRecordContextHelper:
        """
        Return an instance of ``HistoricalRecordContextHelper`` for formatting
        the template context for ``historical_record``.
        """
        pass

    def set_history_delta_changes(
        self,
        request,
        historical_records: Sequence[HistoricalChanges],
        foreign_keys_are_objs=True,
    ):
        """
        Add a ``history_delta_changes`` attribute to all historical records
        except the first (oldest) one.

        :param request:
        :param historical_records:
        :param foreign_keys_are_objs: Passed to ``diff_against()`` when calculating
               the deltas; see its docstring for details.
        """
        pass

    def history_view_title(self, request, obj):
        pass

    def response_change(self, request, obj):
        pass

    def history_form_view(self, request, object_id, version_id, extra_context=None):
        pass

    def history_form_view_title(self, request, obj):
        pass

    def render_history_view(self, request, template, context, **kwargs):
        """Catch call to render, to allow overriding."""
        pass

    def save_model(self, request, obj, form, change):
        """Set special model attribute to user for reference after save"""
        pass

    @property
    def content_type_model_cls(self):
        """Returns the ContentType model class."""
        pass

    def revert_disabled(self, request, obj=None):
        """If `True`, hides the "Revert" button in the `submit_line.html` template."""
        pass

    def has_view_permission(self, request, obj=None):
        pass

    def has_change_permission(self, request, obj=None):
        pass

    def has_view_or_change_permission(self, request, obj=None):
        pass

    def has_view_history_or_change_history_permission(self, request, obj=None):
        pass

    def has_view_history_permission(self, request, obj=None):
        pass

    def has_change_history_permission(self, request, obj=None):
        pass

    @property
    def enforce_history_permissions(self):
        pass
