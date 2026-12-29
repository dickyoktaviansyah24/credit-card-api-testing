# Workflow Jira

```mermaid
stateDiagram-v2
  [*] --> Open
  Open --> InProgress: developer mengerjakan
  InProgress --> Fixed
  Fixed --> Retest: QA tes ulang
  Retest --> Closed: lulus
  Retest --> Reopened: masih gagal
  Reopened --> InProgress
```

| Peran | Tugas di Jira |
|---|---|
| Product Owner | Membuat epic dan story, menentukan prioritas, menerima hasil UAT |
| Developer | Mengambil bug, memperbaiki, mengisi catatan perbaikan |
| QA | Membuat bug, melampirkan bukti, retest, menutup tiket |
