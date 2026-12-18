CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

INSERT INTO users(name) VALUES
('Nguyen Van A'),
('Tran Van B'),
('Le Van C');