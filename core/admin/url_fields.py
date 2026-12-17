from django.db import models

ASSUME_HTTPS = {models.URLField: {"assume_scheme": "https"}}
