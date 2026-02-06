from django.db import models

# Create your models here.
class details(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=100)
    password=models.CharField(max_length=100)


class categories(models.Model):
    name=models.CharField(max_length=100)
    def __str__(self):
        return self.name
    

class item(models.Model):
    category = models.ForeignKey(categories,on_delete=models.CASCADE,related_name='items')
    item_name=models.CharField(max_length=100)
    item_description=models.CharField(max_length=200)
    item_price=models.IntegerField()
    special=models.BooleanField(default=True)
    discount=models.PositiveBigIntegerField(blank=True,null=True,default=0)
   
    image=models.ImageField(upload_to="images/",blank=True,null=True)#blank = image Field can be left empty in forms(blank=True: lets you skip uploading an image in the admin form.)
                                                                    #,  null=Field can store NULL in database(null=True: stores NULL in the database if no image is uploaded.)
    
    
   
    def __str__(self):
        return self.item_name    
    # orm object relational mapping
    #if boolean ==true: 
      #

class Cart(models.Model):
    user = models.ForeignKey(details, on_delete=models.CASCADE)
    item = models.ForeignKey(item, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    

    def __str__(self):
        return f"{self.user.name} - {self.item.item_name} ({self.quantity})"

    def total_price(self):
        if self.item.special:
            discound_price = self.item.item_price *(1- self.item.discount / 100)
            total=self.quantity*discound_price
            
        else:
            total=self.quantity * self.item.item_price
        return total    
class payment(models.Model):
    user_name=models.CharField(max_length=100)
    card_number=models.IntegerField(max_length=16,null=True)
    debit_number=models.IntegerField(max_length=16,null=True)
    expiry_date=models.DateField()
    ccv_number=models.IntegerField(max_length=3)
    status = models.CharField(
        max_length=20,
        default="success",   # ✅ Default value
        choices=[("success", "Success"), ("failed", "Failed"), ("pending", "Pending")]
    )