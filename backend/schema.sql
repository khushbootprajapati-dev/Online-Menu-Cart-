CREATE DATABASE IF NOT EXISTS dora_restaurant CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE dora_restaurant;

CREATE TABLE IF NOT EXISTS food_items (
 id INT UNSIGNED NOT NULL PRIMARY KEY,
 name VARCHAR(120) NOT NULL,
 category VARCHAR(60) NOT NULL,
 diet ENUM('Veg','Non-Veg') NOT NULL DEFAULT 'Veg',
 price DECIMAL(10,2) NOT NULL,
 description VARCHAR(500) NOT NULL DEFAULT '',
 image_url VARCHAR(1000) NOT NULL DEFAULT '',
 is_available TINYINT(1) NOT NULL DEFAULT 1,
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
 updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS restaurant_tables (
 id INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
 table_number INT UNSIGNED NOT NULL UNIQUE,
 table_label VARCHAR(40) NOT NULL,
 table_status ENUM('Available','Occupied','Reserved') NOT NULL DEFAULT 'Available',
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS orders (
 id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
 table_id INT UNSIGNED NOT NULL,
 customer_name VARCHAR(100) NOT NULL,
 phone VARCHAR(25) NOT NULL,
 status ENUM('Received','Preparing','Ready','Served','Cancelled') NOT NULL DEFAULT 'Received',
 subtotal DECIMAL(10,2) NOT NULL,
 tax DECIMAL(10,2) NOT NULL DEFAULT 0,
 total DECIMAL(10,2) NOT NULL,
 payment_method VARCHAR(40) NOT NULL DEFAULT 'Cash at counter',
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
 updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
 CONSTRAINT fk_orders_table FOREIGN KEY (table_id) REFERENCES restaurant_tables(id),
 INDEX idx_orders_status_created (status, created_at)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS order_details (
 id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
 order_id BIGINT UNSIGNED NOT NULL,
 food_item_id INT UNSIGNED NOT NULL,
 item_name VARCHAR(120) NOT NULL,
 unit_price DECIMAL(10,2) NOT NULL,
 quantity INT UNSIGNED NOT NULL,
 line_total DECIMAL(10,2) NOT NULL,
 CONSTRAINT fk_details_order FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
 CONSTRAINT fk_details_food FOREIGN KEY (food_item_id) REFERENCES food_items(id),
 INDEX idx_order_details_order (order_id)
) ENGINE=InnoDB;

INSERT INTO restaurant_tables (table_number, table_label)
VALUES (1,'Table 1'),(2,'Table 2'),(3,'Table 3'),(4,'Table 4'),(5,'Table 5'),(6,'Table 6'),(7,'Table 7'),(8,'Table 8'),(9,'Table 9'),(10,'Table 10')
ON DUPLICATE KEY UPDATE table_label=VALUES(table_label);

INSERT INTO food_items (id,name,category,diet,price,description,image_url,is_available)
VALUES
(1,'Margherita Pizza','Pizza','Veg',249,'Classic cheese, tomato and fresh basil.','https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=800&q=85',1),
(2,'Classic Burger','Burger','Veg',179,'A juicy veggie patty with crisp lettuce.','https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=800&q=85',1),
(3,'Chicken Biryani','Biryani','Non-Veg',229,'Fragrant rice with aromatic spices.','https://commons.wikimedia.org/wiki/Special:FilePath/ChickenBiryani.jpg?width=900',1),
(4,'Farmhouse Pizza','Pizza','Veg',299,'Loaded with colourful fresh vegetables.','https://images.unsplash.com/photo-1513104890138-7c749659a591?w=800&q=85',1),
(5,'Crispy Burger','Burger','Veg',199,'Crunchy patty with a delicious special sauce.','https://images.unsplash.com/photo-1550547660-d9450f859349?w=800&q=85',1),
(6,'Paneer Biryani','Biryani','Veg',209,'A flavourful vegetarian biryani.','https://images.pexels.com/photos/9609859/pexels-photo-9609859.jpeg?auto=compress&cs=tinysrgb&w=900',1),
(7,'Creamy Alfredo Pasta','Pasta','Veg',239,'Creamy white sauce pasta with herbs.','https://images.unsplash.com/photo-1645112411341-6c4fd023714a?w=800&q=85',1),
(8,'Red Sauce Pasta','Pasta','Veg',219,'Tangy tomato sauce tossed with pasta.','https://images.unsplash.com/photo-1551183053-bf91a1d81141?w=800&q=85',1),
(9,'Veg Hakka Noodles','Chinese','Veg',169,'Stir-fried noodles with crunchy vegetables.','https://images.pexels.com/photos/3926121/pexels-photo-3926121.jpeg?auto=compress&cs=tinysrgb&w=900',1),
(10,'Veg Manchurian','Chinese','Veg',189,'Crispy vegetable balls in a tasty sauce.','https://images.pexels.com/photos/28674530/pexels-photo-28674530.jpeg?auto=compress&cs=tinysrgb&w=900',1),
(11,'Masala Dosa','South Indian','Veg',149,'Golden dosa served with chutney and sambar.','https://commons.wikimedia.org/wiki/Special:FilePath/MasalaDosa.jpg?width=900',1),
(12,'Idli Sambar','South Indian','Veg',99,'Soft idlis with warm sambar and chutney.','https://b.zmtcdn.com/data/pictures/chains/8/21587578/3df0325dd40ec88cc4bd26d70b87e94e.jpg',1),
(13,'Crispy French Fries','Snacks','Veg',109,'Golden salted fries, crisp and delicious.','https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=800&q=85',1),
(14,'Paneer Tikka','Snacks','Veg',229,'Spiced paneer cubes grilled with peppers.','https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=800&q=85',1),
(15,'Gulab Jamun','Dessert','Veg',89,'Soft sweet dumplings in fragrant syrup.','https://images.pexels.com/photos/37294501/pexels-photo-37294501.jpeg?auto=compress&cs=tinysrgb&w=900',1),
(16,'Chocolate Brownie','Dessert','Veg',129,'Rich chocolate brownie for a sweet finish.','https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=800&q=85',1),
(17,'Cold Coffee','Drinks','Veg',119,'Chilled creamy coffee.','https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=800&q=85',1),
(18,'Fresh Lemonade','Drinks','Veg',79,'Refreshing lemon drink served chilled.','https://commons.wikimedia.org/wiki/Special:FilePath/Glass_sparkling_lemonade.jpg?width=900',1),
(19,'Veg Chow Mein','Noodles','Veg',159,'Classic street-style noodles with fresh vegetables.','https://images.pexels.com/photos/3926121/pexels-photo-3926121.jpeg?auto=compress&cs=tinysrgb&w=900',1),
(20,'Schezwan Noodles','Noodles','Veg',179,'Spicy noodles tossed in bold Schezwan sauce.','https://ghydastuzabzfzpsihkb.supabase.co/storage/v1/object/public/post-images/featured/1769715562304-7pc18.png',1),
(21,'Hakka Noodles','Noodles','Veg',169,'Wok-tossed noodles with crunchy vegetables.','https://www.ohmyveg.co.uk/wp-content/webp-express/webp-images/uploads/2024/08/hakka-noodles-1200x1200.jpg.webp',1),
(22,'Chicken Noodles','Noodles','Non-Veg',209,'Stir-fried noodles with chicken and vegetables.','https://www.thambiskitchen.co.uk/cdn/shop/files/ChickenNoodles.png?v=1699356513',1),
(23,'Cheese Pizza','Pizza','Veg',279,'A cheesy favourite with a golden crust.','https://images.unsplash.com/photo-1571407970349-bc81e7e96d47?w=800&q=85',1),
(24,'BBQ Chicken Pizza','Pizza','Non-Veg',349,'Chicken, smoky barbecue sauce and melted cheese.','https://images.unsplash.com/photo-1513104890138-7c749659a591?w=800&q=85',1),
(25,'Chicken Burger','Burger','Non-Veg',229,'Crispy chicken patty with fresh lettuce.','https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=800&q=85',1),
(26,'Paneer Butter Masala','Indian','Veg',249,'Paneer cubes in a rich creamy tomato gravy.','https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=800&q=85',1),
(27,'Chole Bhature','Indian','Veg',169,'Fluffy bhature served with spicy chickpea curry.','https://commons.wikimedia.org/wiki/Special:FilePath/CHOLE_BHATURE.JPG?width=900',1),
(28,'Veg Fried Rice','Chinese','Veg',159,'Wok-fried rice with mixed vegetables.','https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=800&q=85',1),
(29,'Spring Rolls','Chinese','Veg',149,'Crispy rolls filled with seasoned vegetables.','https://commons.wikimedia.org/wiki/Special:FilePath/Veg_Spring_Roll.jpg?width=900',1),
(30,'Mango Milkshake','Drinks','Veg',129,'A chilled creamy mango shake.','https://images.unsplash.com/photo-1623065422902-30a2d299bbe4?w=800&q=85',1),
(31,'Egg Biryani','Biryani','Non-Veg',199,'Aromatic basmati rice with boiled eggs and fragrant biryani spices.','https://commons.wikimedia.org/wiki/Special:FilePath/Egg_Biryani.jpg?width=900',1),
(32,'Mutton Biryani','Biryani','Non-Veg',299,'A rich, flavourful biryani with tender mutton and aromatic spices.','https://commons.wikimedia.org/wiki/Special:FilePath/Mutton_Biryani.jpg?width=900',1)
ON DUPLICATE KEY UPDATE name=VALUES(name),category=VALUES(category),diet=VALUES(diet),price=VALUES(price),description=VALUES(description),image_url=VALUES(image_url);
