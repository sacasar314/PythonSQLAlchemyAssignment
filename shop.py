from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Boolean, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker

# Create a new SQLAlchemy engine, base and session
engine = create_engine('sqlite:///shop.db')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

# -----------------------------
# MODELS
# -----------------------------

# Define the User model
class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)

    # Relationship: One user can have many orders
    orders = relationship('Order', back_populates='user', cascade='all, delete')

    # The __repr__ method is used to define a string representation of an object.
    # It provides a string that is useful for debugging and development.
    def __repr__(self):
        return f"<User(id={self.id}, name='{self.name}', email='{self.email}')>"


# Define the Product model
class Product(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Integer, nullable=False)

    # Relationship: One product can be in many orders
    orders = relationship('Order', back_populates='product', cascade='all, delete')

    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}', price={self.price})>"
    

# Define the Order model
class Order(Base):
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    quantity = Column(Integer, nullable=False)
    # Bonus columns to track order status
    is_paid = Column(Boolean, default=False)
    is_shipped = Column(Boolean, default=False)
    
    # Relationships to User and Product
    user = relationship('User', back_populates='orders')
    product = relationship('Product', back_populates='orders')

    def __repr__(self):
        return f"<Order(id={self.id}, user_id={self.user_id}, product_id={self.product_id}, quantity={self.quantity}, is_paid={self.is_paid}, is_shipped={self.is_shipped})>"
    

# Create all tables in the database
Base.metadata.create_all(engine)


# -----------------------------
# SAMPLE DATA
# -----------------------------

# Clear old data for testing
session.query(Order).delete()
session.query(User).delete()
session.query(Product).delete()
session.commit()

# Create sample users
user1 = User(name='Alice', email='alice@example.com')
user2 = User(name='Bob', email='bob@example.com')

# Create sample products
product1 = Product(name='Laptop', price=1200)
product2 = Product(name='Smartphone', price=800)
product3 = Product(name='Headphones', price=100)

# Add users and products to the session and commit
session.add_all([user1, user2, product1, product2, product3])
session.commit()

# Create sample orders
order1 = Order(user_id=user1.id, product_id=product1.id, quantity=1, is_paid=True, is_shipped=False)
order2 = Order(user_id=user1.id, product_id=product3.id, quantity=2, is_paid=False, is_shipped=False)
order3 = Order(user_id=user2.id, product_id=product2.id, quantity=1, is_paid=True, is_shipped=True)
order4 = Order(user_id=user2.id, product_id=product3.id, quantity=3, is_paid=False, is_shipped=False)

# Add orders to the session and commit
session.add_all([order1, order2, order3, order4])
session.commit()


# -----------------------------
# QUERIES
# -----------------------------

# Retrieve all users and print their information
print("Users:")
users = session.query(User).all()
for user in users:
    print(user)

# Retrieve all products and print their information
print("\nProducts:")
products = session.query(Product).all()
for product in products:
    print(product)

# Retrieve all orders, showing the user's name, product's name, quantity, and order status
print("\nOrders:")
orders = session.query(Order).all()
for order in orders:
    print(f"Order ID: {order.id}, User: {order.user.name}, Product: {order.product.name}, Quantity: {order.quantity}, Paid: {order.is_paid}, Shipped: {order.is_shipped}")

# Retrieve all orders for a specific user (e.g., Alice)
print("\nOrders for Alice:")
alice_orders = session.query(Order).join(User).filter(User.name == 'Alice').all()
for order in alice_orders:
    print(f"Order ID: {order.id}, Product: {order.product.name}, Quantity: {order.quantity}, Paid: {order.is_paid}, Shipped: {order.is_shipped}")

# Update a product's price (e.g., change the price of the Laptop to 1100)
laptop = session.query(Product).filter_by(name='Laptop').first()
if laptop:
    laptop.price = 1100
    session.commit()
    print(f"\nUpdated Laptop price: {laptop}")

# Retriee all orders that haven't shipped yet
print("\nOrders that haven't shipped yet:")
unshipped_orders = session.query(Order).filter_by(is_shipped=False).all()
for order in unshipped_orders:
    print(f"Order ID: {order.id}, User: {order.user.name}, Product: {order.product.name}, Quantity: {order.quantity}, Paid: {order.is_paid}, Shipped: {order.is_shipped}")

# Count total number of orders per user
print("\nTotal number of orders per user:")
order_counts = session.query(User.name, func.count(Order.id)).join(Order).group_by(User.id).all()
for name, count in order_counts:
    print(f"User: {name}, Total Orders: {count}")

# Delete a user by ID (e.g., delete Bob and all his orders)
bob = session.query(User).filter_by(name='Bob').first()
if bob:
    session.delete(bob)
    session.commit()
    print(f"\nDeleted user: {bob}")

# Verify that Bob and his orders have been deleted
print("\nRemaining users:")
remaining_users = session.query(User).all()
for user in remaining_users:
    print(user)