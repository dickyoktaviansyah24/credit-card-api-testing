# Portofolio QA Manual: Pengajuan Kartu Kredit (Simulasi)

> Proyek latihan pribadi. Semua data, API, dan aturan bisnis adalah **dummy**, bukan milik bank atau perusahaan mana pun.

## Alur
```mermaid
flowchart TD
  A[Review requirement] --> B[Test plan dan test case] --> C[SIT] --> D[Bug di Jira]
  D -->|retest| C
  C --> E[UAT] --> F[Deployment] --> G[Piloting] --> H[Laporan]
```

## Cara menjalankan (Python 3)
1. `python run.py` menjalankan 8 tes API dan menulis `results/api_results.csv`.
2. Untuk tes manual: `python mock/mock_api.py`, lalu impor `api/postman_collection.json` ke Postman.
3. Database: buka `db/dummy.db` (SQLite) dengan HeidiSQL dan pakai `db/validation.sql`. Untuk MySQL/PostgreSQL, jalankan `db/setup_mysql.sql` atau `db/setup_postgresql.sql`, lalu `db/check.sql`.
4. Performance: buka `perf/load_test.jmx` di JMeter (10 user).

## Isi
`docs/` test plan, test case, RTM, laporan SIT, UAT, deployment · `jira/` bug, workflow, CSV impor · `api/` Postman · `db/` SQL · `perf/` JMeter

## Hasil
8 tes API dijalankan: 6 pass, 2 fail (bug sengaja ditanam di mock API untuk latihan). Tes UI Android/iOS belum dijalankan.
