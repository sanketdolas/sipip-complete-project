"""
Accounts App Signals
Django signal handlers for user creation and profile management
"""
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone
from accounts.models import User, Employee, Stakeholder
import logging

logger = logging.getLogger(__name__)


@receiver(post_save, sender=User)
def create_employee_on_user_creation(sender, instance, created, **kwargs):
    """
    Create Employee profile when user with 'employee' role is created
    """
    if created and instance.role == 'employee':
        try:
            # Check if employee already exists
            if not hasattr(instance, 'employee'):
                Employee.objects.create(
                    user=instance,
                    employee_id=f"EMP{instance.id.hex[:6].upper()}",
                    department='Unassigned',
                    designation='Employee',
                    join_date=timezone.now().date(),
                )
                logger.info(f'Employee profile created for {instance.email}')
        except Exception as e:
            logger.error(f'Error creating employee profile: {str(e)}')


@receiver(post_save, sender=User)
def create_stakeholder_on_user_creation(sender, instance, created, **kwargs):
    """
    Create Stakeholder profile when user with 'stakeholder' role is created
    """
    if created and instance.role == 'stakeholder':
        try:
            # Check if stakeholder already exists
            if not hasattr(instance, 'stakeholder'):
                Stakeholder.objects.create(
                    user=instance,
                    company_name=f"{instance.first_name}'s Organization",
                    contact_name=instance.full_name,
                    contact_email=instance.email,
                )
                logger.info(f'Stakeholder profile created for {instance.email}')
        except Exception as e:
            logger.error(f'Error creating stakeholder profile: {str(e)}')


@receiver(post_save, sender=User)
def update_user_last_login(sender, instance, **kwargs):
    """
    Track user last login updates
    """
    # This is optional - Django already tracks last_login
    # This handler can be extended for custom logic
    pass
