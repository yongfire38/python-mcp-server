CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    stock INTEGER NOT NULL
);

INSERT INTO products (id, name, category, stock) VALUES 
(1, '사과', '식품', 5),
(2, '바나나', '식품', 32),
(3, '노트', '문구', 8),
(4, '연필', '문구', 3),
(5, '우유', '음료', 12);