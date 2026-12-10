-- Precios de los productos de SuperFresco.
-- Son los mismos 40 productos de la base oltp_superfresco del Módulo 2.
-- Se carga con:  python cargar_productos.py

DROP TABLE IF EXISTS producto;

CREATE TABLE producto (
    sku        VARCHAR(20)    PRIMARY KEY,
    nombre     VARCHAR(120)   NOT NULL,
    categoria  VARCHAR(60)    NOT NULL,
    precio     NUMERIC(14,2)  NOT NULL
);

INSERT INTO producto (sku, nombre, categoria, precio) VALUES
  ('SKU001','Leche entera 1L',        'Lácteos',   3800),
  ('SKU002','Leche deslactosada 1L',  'Lácteos',   4200),
  ('SKU003','Yogur griego 150g',      'Lácteos',   2500),
  ('SKU004','Queso campesino 250g',   'Lácteos',   7800),
  ('SKU005','Mantequilla 125g',       'Lácteos',   4600),
  ('SKU006','Pan tajado',             'Panadería', 3200),
  ('SKU007','Pan integral',           'Panadería', 4800),
  ('SKU008','Mogolla x6',             'Panadería', 1200),
  ('SKU009','Croissant',              'Panadería', 2800),
  ('SKU010','Tostadas 200g',          'Panadería', 5200),
  ('SKU011','Arroz 1kg',              'Granos',    3000),
  ('SKU012','Fríjol 500g',            'Granos',    4200),
  ('SKU013','Lenteja 500g',           'Granos',    3600),
  ('SKU014','Garbanzo 500g',          'Granos',    5200),
  ('SKU015','Maíz pira 500g',         'Granos',    2800),
  ('SKU016','Gaseosa 1.5L',           'Bebidas',   4500),
  ('SKU017','Agua 600ml',             'Bebidas',   1800),
  ('SKU018','Jugo caja 1L',           'Bebidas',   5200),
  ('SKU019','Café molido 250g',       'Bebidas',   9800),
  ('SKU020','Té helado 1L',           'Bebidas',   3900),
  ('SKU021','Jabón barra',            'Aseo',      2500),
  ('SKU022','Detergente 1kg',         'Aseo',      8600),
  ('SKU023','Shampoo 400ml',          'Aseo',     12500),
  ('SKU024','Papel higiénico x4',     'Aseo',      7800),
  ('SKU025','Crema dental',           'Aseo',      5400),
  ('SKU026','Pechuga de pollo 1kg',   'Carnes',   12800),
  ('SKU027','Carne molida 1kg',       'Carnes',   16500),
  ('SKU028','Costilla de cerdo 1kg',  'Carnes',   14200),
  ('SKU029','Salchicha x5',           'Carnes',    6800),
  ('SKU030','Jamón 250g',             'Carnes',    7200),
  ('SKU031','Banano (kg)',            'Frutas y Verduras', 2600),
  ('SKU032','Tomate (kg)',            'Frutas y Verduras', 3800),
  ('SKU033','Papa (kg)',              'Frutas y Verduras', 2400),
  ('SKU034','Cebolla (kg)',           'Frutas y Verduras', 3200),
  ('SKU035','Manzana (kg)',           'Frutas y Verduras', 6500),
  ('SKU036','Papas fritas',           'Snacks',    2800),
  ('SKU037','Galletas',               'Snacks',    3600),
  ('SKU038','Chocolatina',            'Snacks',    1800),
  ('SKU039','Maní 150g',              'Snacks',    3200),
  ('SKU040','Gomitas',                'Snacks',    2400);
