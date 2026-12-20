# Phòng Lab Vũ Trụ

Phim trường minh họa khoa học tiếng Việt chạy CPU. Danh mục gốc ở [AGENTS.md](AGENTS.md) và [Excel 50 tập](Phong-Lab-Vu-Tru-50-video-dai.xlsx).

```bash
python -m pipeline.inventory
python -m pipeline.studio render SC017
python -m pipeline.studio batch PL AST EQ BIO GEO GFX FX SC CAM --sheets qa
python -m pipeline.media SFX --evidence qa
```

- [QA theo 410 ID](MASTER_ASSET_QA.csv) và [bằng chứng kiểm thử](qa/)
- [Cách chạy lại](docs/RUNBOOK.md) và [tiến độ](docs/PROGRESS.md)
- [Thư viện tài sản](docs/ASSET_BIBLE.md), [bối cảnh và camera](docs/SCENE_BIBLE.md), [ánh xạ 50 tập](scenes/episodes.tsv)
