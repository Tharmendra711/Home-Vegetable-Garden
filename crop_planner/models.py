from django.db import models

class Crop(models.Model):
    CATEGORY_CHOICES = [
        ('VEGETABLE', 'Vegetable'),
        ('LEGUME', 'Legume'),
        ('GOURD', 'Gourd'),
    ]
    
    name = models.CharField(max_length=100, unique=True)
    row_spacing_cm = models.DecimalField(max_digits=5, decimal_places=2)
    in_row_spacing_cm = models.DecimalField(max_digits=5, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    planting_season = models.TextField()
    harvest_time = models.TextField()
    is_vine = models.BooleanField(default=False)
    is_bush = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    @property
    def spacing_display(self):
        return f"{self.row_spacing_cm} × {self.in_row_spacing_cm} cm"

class Plot(models.Model):
    SHAPE_CHOICES = [
        ('rectangle', 'Rectangle'),
        ('circle', 'Circle'),
        ('irregular', 'Irregular'),
    ]
    
    name = models.CharField(max_length=100, blank=True)
    shape = models.CharField(max_length=20, choices=SHAPE_CHOICES)
    length_m = models.DecimalField(max_digits=8, decimal_places=2)
    width_m = models.DecimalField(max_digits=8, decimal_places=2)
    border_margin = models.DecimalField(max_digits=4, decimal_places=2, default=0.5)
    walkway_width = models.DecimalField(max_digits=4, decimal_places=2, default=0.3)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name or 'Unnamed'} - {self.shape}"
