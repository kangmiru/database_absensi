from django.db import models

# Create your models here.
class User(models.Model):
    TYPES_STATUS = [
        ('aktif', 'aktif'),
        ('non-aktif', 'non-aktif')
    ]
    name = models.CharField(max_length=255, null=False, blank=False)
    reg_number = models.CharField(max_length=20, null=True, blank=True)
    status = models.CharField(max_length=20, choices=TYPES_STATUS)

    class Meta:
        db_table = 'user'

class Role(models.Model):
    role_name = models.CharField(max_length=30, null=False, blank=False)
    description = models.TextField(null=False, blank=False)

    class Meta:
        db_table = 'role'

class UserRole(models.Model):
    user_id = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    role_id = models.ForeignKey(Role, on_delete=models.CASCADE, null=True, blank=True)

    class Meta:
        db_table = 'user_role'

class NfcCard(models.Model):
    TYPES_STATUS = [
            ('aktif', 'aktif'),
            ('non-aktif', 'non-aktif')
    ]
    uid = models.CharField(max_length=30, null=False, blank=False)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    status = models.CharField(max_length=20, choices=TYPES_STATUS)

    class Meta:
        db_table = 'nfc_card'

class Attendance(models.Model):
    TYPES_ATTENDANCE = [
        ('sakit', 'sakit'),
        ('tanpa_keterangan', 'tanpa keterangan'),
        ('hadir', 'hadir'),
    ]
    user_id = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    att_time =models.DateTimeField(auto_now_add=True)
    att_status = models.CharField(max_length=35, choices=TYPES_ATTENDANCE)

    class Meta:
        db_table = 'attendance'