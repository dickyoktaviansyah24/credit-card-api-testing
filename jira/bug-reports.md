# Tiket Bug (format Jira, data dummy)

## BUG-001: API menerima NIK 15 digit
- **Issue type:** Bug
- **Status:** Open
- **Severity / Priority:** High / High
- **Environment:** SIT lokal (mock API)
- **Linked test:** TC02
- **Steps:** POST /api/v1/applications dengan NIK 15 digit
- **Expected:** HTTP 400
- **Actual:** HTTP 201, data tersimpan
- **Evidence:** results/api_results.csv

## BUG-002: Pengajuan ganda untuk NIK yang sama diterima
- **Issue type:** Bug
- **Status:** Open
- **Severity / Priority:** High / High
- **Environment:** SIT lokal (mock API)
- **Linked test:** TC05
- **Steps:** Kirim data valid yang sama dua kali
- **Expected:** HTTP 409 pada kiriman kedua
- **Actual:** HTTP 201, dua data tersimpan
- **Evidence:** results/api_results.csv
