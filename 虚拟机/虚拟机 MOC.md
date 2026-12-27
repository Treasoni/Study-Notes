---
type: moc
status: active
created: 2026-07-30
updated: 2026-09-18
tags:
  - moc
  - 虚拟机
  - index
---

# 虚拟机 MOC

> [!summary] 目录概览
> 虚拟化技术的实操指南与原理笔记，涵盖 VMware Workstation 使用、虚拟网络模式、固件选型与启动排错等内容。

---

## 概念与入门

- [[概念与入门/虚拟机的概念和使用]] - 零基础入门虚拟机：概念、VirtualBox/VMware 实操、快照、网络与选型避坑 #虚拟机 #入门 #教程

## 固件与启动

- [[固件与启动/虚拟机固件选择 BIOS 与 UEFI]] - 建机前定固件：Legacy BIOS/SeaBIOS 与 UEFI/OVMF 的选型决策表、VMware/VirtualBox/PVE 三平台开启 UEFI 的前置条件，以及「切固件起不来 / 停在 EFI Shell / Secure Boot 拦截」的症状 → 根因 → 处置表 #虚拟机 #固件 #UEFI #排错

## VMware 实操

- [[VMware 实操/VMware Workstation Player 安装 Windows 虚拟机]] - 从零开始在 VMware Player 上安装 Windows 10/11 虚拟机的完整教程 #VMware #教程
- [[VMware 实操/VMware 获取虚拟机所有权失败]] - VMware 虚拟机锁文件报错的解决方法 #VMware #故障排查
- [[VMware 实操/VMware 启动出现 No Media 报错]] - VMware 虚拟机启动时 "No Media" 错误的排查与解决方法 #VMware #故障排查
- [[VMware 实操/VMware NAT 模式静态 IP 网关错误排错]] - VMware NAT 模式下静态 IP 网关误配 `.1`（应为 `.2`）导致整机外网断连的排错实战 #VMware #排错

## 虚拟网络原理

- [[虚拟机/虚拟网络模式/00_索引.md]] - 虚拟网络模式系列笔记入口（10 章，从 VLAN 到 CNI） #virtual-networking #index

## 镜像与磁盘格式

- [[镜像与磁盘/ISO与IMG镜像区别与格式速查]] - **概念篇**：镜像文件格式地图，三大类分类法 + 全格式速查（ISO / IMG / raw / qcow2 / vmdk / vdi / vhd(x) / OVA / wim / squashfs…）与 PVE 导入路径对照 #镜像 #虚拟机
- [[镜像与磁盘/ISO与IMG镜像烧录方法对比]] - **操作篇**：ISO 与 IMG / raw / qcow2 烧录/写盘方法对比（工具层 + 物理机 + 虚拟机流程，含 qcow2 转 raw 实操） #镜像 #烧录 #写盘 #虚拟机 #教程

---

## 学习路径建议

> [!tip] 阅读顺序
> 1. **零基础入门**: 先看 [[概念与入门/虚拟机的概念和使用]]，建立虚拟机概念全貌，并跟着 VirtualBox / VMware 两章动手建机
> 2. **VMware 上手**: 参考 [[VMware 实操/VMware Workstation Player 安装 Windows 虚拟机]]，创建第一台 Windows 虚拟机
> 3. **遇到问题**: 锁文件报错参考 [[VMware 实操/VMware 获取虚拟机所有权失败]]；启动 "No Media" 参考 [[VMware 实操/VMware 启动出现 No Media 报错]]
> 4. **深入网络**: 进入 [[虚拟机/虚拟网络模式/00_索引.md]] 系统学习虚拟网络原理
