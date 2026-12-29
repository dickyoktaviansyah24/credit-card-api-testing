-- Buka db/dummy.db di HeidiSQL (tipe koneksi SQLite) saat mock API berjalan
SELECT * FROM applications ORDER BY id DESC;
-- Cari pengajuan ganda (BUG-002)
SELECT nik, COUNT(*) AS jumlah FROM applications GROUP BY nik HAVING COUNT(*) > 1;
-- Cari NIK tidak 16 digit (BUG-001)
SELECT * FROM applications WHERE LENGTH(nik) <> 16;
