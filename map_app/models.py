from django.db import models


class PostgresPointField(models.Field):
    def db_type(self, connection):
        return 'point'  # Говорим базе: используй нативный тип point

    def from_db_value(self, value, expression, connection):
        if value is None:
            return value
        # Postgres возвращает "(1.2,3.4)", превращаем в кортеж (1.2, 3.4)
        return tuple(map(float, value.strip('()').split(',')))

    def get_prep_value(self, value):
        if value is None:
            return None
        # Преобразуем кортеж (lon, lat) в строку PostgreSQL для point: "(x,y)"
        if isinstance(value, tuple) and len(value) == 2:
            return f"({value[0]},{value[1]})"
        return str(value)
    

class ClickLocation(models.Model):
    point = PostgresPointField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        if self.point:
            return f"Point: ({self.point[1]}, {self.point[0]})"
        return "Empty point"
    
    class Meta:
        verbose_name = "Click Location"
        verbose_name_plural = "Click Locations"

