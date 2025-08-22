from django.db import models

class Personal (models.Model):
    id_personal = models.AutoField(db_column='id_personal', primary_key=True)
    nombre = models.CharField(max_length=45)
    apellido = models.CharField(max_length=45)

    class Meta:
        db_table = 'personal'

    def str(self):
        return f"{self.nombre} {self.apellido}"