# Test Plan (struktur mengacu ISO/IEC/IEEE 29119-3, disederhanakan)
**Proyek:** Simulasi peningkatan pengajuan kartu kredit mobile dan Backend API

- **Ruang lingkup:** API pengajuan dan cek status, validasi data, database. UI Android/iOS direncanakan, belum ada aplikasinya.
- **Di luar lingkup:** integrasi asli LOS dan Cardlink, security test mendalam.
- **Jenis tes:** functional, SIT, regression, UAT, performance ringan.
- **Peran:** PO (requirement, UAT), Developer (perbaikan), Test Leader (jadwal), QA (tes dan laporan).
- **Alat:** Jira, Confluence, Postman, HeidiSQL, Visual Studio code, JMeter.
- **Entry criteria:** requirement disetujui, API bisa diakses, data dummy siap.
- **Exit criteria:** semua tes High dijalankan, tidak ada bug High yang terbuka.
- **Risiko:** pengajuan ganda, data tidak valid masuk, API lambat.
