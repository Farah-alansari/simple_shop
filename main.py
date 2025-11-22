from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship,Mapped,mapped_column

# Setup DatBase Engine & Base
# ------------------------------------------------------

engine = create_engine('sqlite:///simple_shop.db')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()


# Define Table User
# ------------------------------------------------------
class User(Base):
    
    __tablename__= 'user'
    
    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str] = mapped_column(String(100))
    email:Mapped[str] = mapped_column(String(200), unique=True)
    
    #Set up relationships
    orders = relationship('Order', back_populates= 'user',cascade = "all,delete")

# Define Table Products
# ------------------------------------------------------
class Product(Base):
    
    __tablename__='product'
    
    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str]= mapped_column(String(100))
    price:Mapped[int]= mapped_column(Integer)  
    
    #Set up relationships
    orders = relationship('Order', back_populates='product')
    
    
#Define Table Order
# ------------------------------------------------------
class Order(Base):
      
    __tablename__='order'
    
    id:Mapped[int] = mapped_column(primary_key=True)
    user_id:Mapped[int] = mapped_column(ForeignKey('user.id'))
    product_id:Mapped[int] = mapped_column(ForeignKey('product.id'))
    quantity:Mapped[int] = mapped_column(Integer)
    status:Mapped[bool] = mapped_column(Boolean, default= False)
    
    #Set up relationships
    user = relationship('User',back_populates= 'orders')
    product = relationship('Product',back_populates= 'orders')
    

# Create Tables in SQL DB
# ------------------------------------------------------
Base.metadata.create_all(engine)


#Insert Data
# ------------------------------------------------------

#Create 2 users
user1 = User(name='Farah', email='fna@hotmail.com')
user2 = User(name='Fadi', email='fwh@outlook.com')

#Create 3 products
product1=Product(name='Laptop',price=1500)
product2=Product(name='Keyboard', price=90)
product3=Product(name='Mouse', price=50)

#Create 4 orders
order1=Order(user=user1,product=product1,quantity=1)
order2=Order(user=user1,product=product3,quantity=3)
order3=Order(user=user2,product=product1,quantity=1)
order4=Order(user=user2,product=product2,quantity=2)

session.add(user1)
session.add(user2)
session.add(product1)
session.add(product2)
session.add(product3)
session.add(order1)
session.add(order2)
session.add(order3)
session.add(order4)

session.commit()


#Retrieve all users
# ------------------------------------------------------
users= session.query(User).all()
for user in users:
    print(f"Name:{user.name} , Email: {user.email}")
    
#Retrieve all products
# ------------------------------------------------------
products= session.query(Product).all()
for product in products:
    print(f"Name:{product.name} , Price: {product.price}")
    

#Retrieve all orders
# ------------------------------------------------------
orders=session.query(Order).all()
for order in orders:
    print(f"{order.user.name} ordered {order.product.name} , QTY: {order.quantity}")
    
    
#Update a product’s price.
# ------------------------------------------------------
product_to_update= session.query(Product).filter_by(name="Laptop").first()
if product_to_update :
    product_to_update.price = 1700
    session.commit()
    print("Product price updated successfully.")
else:
    print("Product not found.")
                
#Delete a user by ID.
# ------------------------------------------------------
user_to_delete=session.query(User).get(1)
if user_to_delete:
    session.delete(user_to_delete)
    session.commit()
    print("User deleted successfully.")
else:
    print("User not found.")
    

#Query all orders that are not shipped.
# ------------------------------------------------------
orders_not_shipped = session.query(Order).filter_by(status=False).all()
for order in orders_not_shipped:
    print(f"{order.user.name} ordered {order.product.name} (QTY:{order.quantity}) - Not Shipped .")
    
    
    
#Count the total number of orders per user.
# ------------------------------------------------------
orders= session.query(Order).all()

orders_count={}
for order in orders:
    user_name = order.user.name
    if user_name in orders_count:
        orders_count[user_name] +=1
    else:
        orders_count[user_name] =1

for name,count in orders_count.items():
    print(f"{name} has {count} orders.")
        
