# Docker 笔记：恢复与精简版

2026-10-13 的 Git 备份提交 `90cee671` 记录了 docker/ 的成批删除：40 篇 Markdown（含旧索引和排序规则）与 5 张 PNG。提交记录不能说明删除原因。当前正式目录只剩一个零字节 Docker MOC，本次未动。

## 精简版（10 份）

日常先查 01–03，应用专题按需打开。10 篇均保存在工作区，未写回正式目录。

- [00 Docker 精简导航](output/00%20Docker%20%E7%B2%BE%E7%AE%80%E5%AF%BC%E8%88%AA.md)
- [01 Docker Compose 安装与运维](output/01%20Docker%20Compose%20%E5%AE%89%E8%A3%85%E4%B8%8E%E8%BF%90%E7%BB%B4.md)
- [02 Docker 镜像拉取排错](output/02%20Docker%20%E9%95%9C%E5%83%8F%E6%8B%89%E5%8F%96%E6%8E%92%E9%94%99.md)
- [03 Docker 网络与文件权限](output/03%20Docker%20%E7%BD%91%E7%BB%9C%E4%B8%8E%E6%96%87%E4%BB%B6%E6%9D%83%E9%99%90.md)
- [04 Docker 自托管案例](output/04%20Docker%20%E8%87%AA%E6%89%98%E7%AE%A1%E6%A1%88%E4%BE%8B.md)
- [05 Music Tag Web 上手](output/05%20Music%20Tag%20Web%20%E4%B8%8A%E6%89%8B.md)
- [06 Music Tag Web 批处理](output/06%20Music%20Tag%20Web%20%E6%89%B9%E5%A4%84%E7%90%86.md)
- [07 OpenList 和 WebDAV](output/07%20OpenList%20%E5%92%8C%20WebDAV.md)
- [08 Rclone 挂载给 Docker](output/08%20Rclone%20%E6%8C%82%E8%BD%BD%E7%BB%99%20Docker.md)
- [09 slskd 运维速览](output/09%20slskd%20%E8%BF%90%E7%BB%B4%E9%80%9F%E8%A7%88.md)

## 完整恢复副本

- 卷内路径：`workspace/docker-consolidation/recovered/docker/`。40 篇和 5 张 PNG 均已逐文件比对 Git 对象字节。
- [逐篇清单](01_inventory.md) · [更新核对](updates/update_report.md) · [来源去向和差异](03_batch_log.md)。
- 过往的跨目录链接没有改写；如需追溯仍可读历史副本。精简正文不把旧图片作为依赖。
- 所有组草稿通过静态核对；已确认工作区副本与审阅稿逐字一致。未做 Obsidian 真机渲染及应用部署。
- 若要写回正式目录，须先确认具体新文件及空索引是否覆盖。
