import unittest
import uuid
from datetime import datetime, timedelta
from io import StringIO

from django.apps import apps
from django.contrib.auth import get_user_model
from django.core import management
from django.test import TestCase, TransactionTestCase, override_settings

from simple_history import exceptions, register

from ..tests.models import (
    Choice,
    InheritTracking1,
    InheritTracking2,
    InheritTracking3,
    InheritTracking4,
    ModelWithCustomAttrForeignKey,
    ModelWithCustomAttrOneToOneField,
    ModelWithHistoryInDifferentApp,
    Poll,
    Restaurant,
    TrackedAbstractBaseA,
    TrackedAbstractBaseB,
    TrackedWithAbstractBase,
    TrackedWithConcreteBase,
    UserAccessorDefault,
    UserAccessorOverride,
    UUIDRegisterModel,
    Voter,
)

get_model = apps.get_model
User = get_user_model()
today = datetime(2021, 1, 1, 10, 0)
tomorrow = today + timedelta(days=1)
yesterday = today - timedelta(days=1)


class RegisterTest(TestCase):
    def test_register_no_args(self):
        pass

    def test_register_separate_app(self):
        pass

    def test_reregister(self):
        pass

    def test_register_custome_records(self):
        pass

    def test_register_history_id_field(self):
        pass


class TestUserAccessor(unittest.TestCase):
    def test_accessor_default(self):
        pass

    def test_accessor_override(self):
        pass


class TestInheritedModule(TestCase):
    def test_using_app_label(self):
        pass

    def test_default(self):
        pass


class TestTrackingInheritance(TestCase):
    def test_tracked_abstract_base(self):
        pass

    def test_tracked_concrete_base(self):
        pass

    def test_multiple_tracked_bases(self):
        pass

    def test_tracked_abstract_and_untracked_concrete_base(self):
        pass

    def test_indirect_tracked_abstract_base(self):
        pass

    def test_indirect_tracked_concrete_base(self):
        pass

    def test_registering_with_tracked_abstract_base(self):
        pass


class TestCustomAttrForeignKey(TestCase):
    """https://github.com/django-commons/django-simple-history/issues/431"""

    def test_custom_attr(self):
        pass


class TestCustomAttrOneToOneField(TestCase):
    """https://github.com/django-commons/django-simple-history/issues/870"""

    def test_custom_attr(self):
        pass


@override_settings(MIGRATION_MODULES={})
class TestMigrate(TransactionTestCase):
    def test_makemigration_command(self):
        pass

    def test_migrate_command(self):
        pass


class TestModelWithHistoryInDifferentApp(TestCase):
    """https://github.com/django-commons/django-simple-history/issues/485"""

    def test__different_app(self):
        pass
