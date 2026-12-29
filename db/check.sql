-- 1. Data masuk dan nilainya sesuai form (ganti NIK sesuai data uji)
SELECT id, nik, name, age, income, status FROM applications WHERE nik = '3600000000000001';
-- 2. Pengajuan ganda (BUG-002): harus kosong
SELECT nik, COUNT(*) AS jumlah FROM applications GROUP BY nik HAVING COUNT(*) > 1;
-- 3. NIK bukan 16 karakter (BUG-001): harus kosong
SELECT id, nik FROM applications WHERE CHAR_LENGTH(nik) <> 16;
-- 4. Melanggar aturan umur atau penghasilan: harus kosong
SELECT * FROM applications WHERE age < 21 OR income < 3000000;
-- 5. Field wajib kosong: harus kosong
SELECT * FROM applications WHERE nik IS NULL OR TRIM(name) = '' OR status IS NULL;
