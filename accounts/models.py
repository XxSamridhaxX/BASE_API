from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import RegexValidator
import uuid
from django.utils.translation import gettext_lazy as _
# Create your models here.

phone_num_validator = RegexValidator(
    regex = r'^(?:\+977[- ]?)?(9[678]\d{8})$',
    message = "Invalid phone number format."
)
class User(AbstractUser):
    """
    Docstring for User:
    Custom user model for creating donor and receiver account.
    """

    email = models.EmailField(unique=True)
    phone_number = models.CharField(_("Phone Number"),validators=[phone_num_validator], max_length=15, null= True, blank=True)
    reference_id = models.UUIDField(default = uuid.uuid4, unique=True, editable=False)

    def __str__(self):
        return f"{self.get_full_name()+ "xyzxyzxyz"}"
    
    sfasfsfasdfads
    date_joinedsadf
    dsadsfasdfasdfashfasdhfkhasdkfhgasdfjasdljfhaksd



