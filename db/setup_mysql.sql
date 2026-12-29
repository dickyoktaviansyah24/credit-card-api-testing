-- MySQL (data dummy, jalankan di database latihan)
CREATE TABLE applications (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nik VARCHAR(20) NOT NULL,
  name VARCHAR(100) NOT NULL,
  age INT NOT NULL,
  income BIGINT NOT NULL,
  status VARCHAR(20) NOT NULL
);
INSERT INTO applications (nik,name,age,income,status) VALUES
('3600000000000001','Nasabah Dummy',30,8000000,'SUBMITTED'),
('3600000000000001','Nasabah Dummy',30,8000000,'SUBMITTED'),
('360000000000002','Nasabah Dummy Dua',30,8000000,'SUBMITTED');
