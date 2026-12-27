---
title: "Linux 磁盘与存储管理"
created: 2026-07-29
updated: 2026-07-29
tags: [linux, 磁盘, 存储]
status: completed
source_project: linux-commands
---

> [[linux/linux常用命令/Linux 用户管理|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 软件包管理|下一篇 →]]

> [!note]
> 磁盘空间告警是运维工作中最常见的"深夜电话"触发源之一。本章将系统性地讲解 Linux 磁盘与存储管理相关的核心命令：如何查看磁盘空间（df）、统计目录大小（du）、识别块设备（lsblk）、创建分区（fdisk）、格式化文件系统（mkfs）以及挂载和卸载（mount/umount）。学完本章，你不仅能独立完成磁盘管理的日常操作，还能按流程高效排查磁盘空间告警。

---

## 7.1 查看磁盘空间：df

`df`（disk free）用于查看文件系统的磁盘空间使用情况。它是接到磁盘告警后第一个应该敲下的命令。

### 基本用法

```bash
df                     # 查看所有文件系统的空间使用（单位是 KB）
df -h                  # 人类可读格式（MB/GB/TB）——最常用
df -h /                # 只看根分区
df -h /var/log         # 只看 /var/log 所在分区
df -hT                 # 显示文件系统类型（ext4、xfs、tmpfs 等）
df -i                  # 查看 inode 使用情况
```

**输出示例**：
```bash
$ df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        98G   45G   53G  46% /
/dev/sda2       492G  312G  180G  64% /home
tmpfs            32G  2.1G   30G   7% /dev/shm
/dev/sdb1       3.6T  2.8T  800G  78% /data
```

每一列的含义：

| 列 | 说明 |
|----|------|
| Filesystem | 块设备文件（如 `/dev/sda1`）或虚拟文件系统（如 `tmpfs`） |
| Size | 总容量 |
| Used | 已用空间 |
| Avail | 可用空间 |
| Use% | 使用率百分比 |
| Mounted on | 挂载点（在哪个目录下访问该文件系统） |

> [!tip] 关注 Use% 还是 Avail？
> 多数监控系统根据 **Use%** 告警（如超过 80% 警告、90% 严重）。但在大容量磁盘上，就算 Use% 只有 70%，如果还剩几百 GB 也不急于处理。实践中两个指标都要看：
> ```bash
> # 找出使用率超过 80% 的分区
> df -h | awk 'NR>1 && $5 ~ /^[8-9][0-9]%|100%/ {print $0}'
> ```
> 这个命令跳过标题行（NR>1），筛选第五列以 8、9 开头或 100% 的行。

### 为什么还要看 inode

`df -i` 检查 inode（索引节点）使用情况。inode 是文件系统用于存储文件元数据（权限、大小、位置等）的数据结构。每个文件或目录占用一个 inode。

```bash
$ df -i /data
Filesystem     Inodes IUsed  IFree IUse% Mounted on
/dev/sdb1      244M  244M     0   100% /data
```

> [!warning] inode 耗尽：磁盘有空间但写不进文件
> 一个经典场景：`df -h` 显示还有大量剩余空间，但创建新文件时报错 "No space left on device"。原因是 **inode 耗尽了**。常见于：
> - 邮件服务器队列里有海量小文件
> - 缓存目录产生了数百万个 tiny 文件
> - 程序 BUG 导致无限创建空文件
>
> 排查方法：
> ```bash
> df -i              # 查看 inode 使用率
> find /data -type f | wc -l   # 统计文件数，确认是否 inode 耗尽
> ```

---

## 7.2 统计目录大小：du

`du`（disk usage）用于统计文件或目录占用的磁盘空间。和 `df` 不同，`du` 是递归计算目录下所有文件的总大小。

### 基本用法

```bash
du -sh /var/log              # 查看 /var/log 目录总大小
du -sh /var/log/*.log        # 查看特定文件的大小
du -h --max-depth=1 /home    # 查看 /home 下每个子目录的大小（仅一层）
du -h --max-depth=2 /var     # 查看两层深度的子目录大小
```

**输出示例**：
```bash
$ du -sh /var/log
2.3G    /var/log

$ du -h --max-depth=1 /var/log
1.2G    /var/log/journal
600M    /var/log/nginx
200M    /var/log/syslog
150M    /var/log/auth.log
...
```

### 常用选项速查

| 选项 | 说明 |
|------|------|
| `-s` | 汇总（只显示总计，不列出子目录） |
| `-h` | 人类可读格式 |
| `--max-depth=N` | 限制显示深度 |
| `-c` | 最后显示总计 |
| `-d 1` | 等价于 `--max-depth=1` |

### 实战：找出大文件和目录

这是 `du` 最常用的场景——排查什么占了这么多空间：

```bash
# 找到当前目录下最大的 10 个文件/目录
du -sh ./* | sort -rh | head -10

# 如果文件太多，先限制数量
du -sh ./* | sort -rh | head -10

# 隐藏文件也要检查（以 . 开头的文件）
du -sh .[!.]* ./* 2>/dev/null | sort -rh | head -10
```

**输出示例**：
```bash
$ du -sh ./* | sort -rh | head -5
45G     ./docker
23G     ./node_modules
12G     ./logs
8.5G    ./build
3.2G    ./data
```

> [!tip] sort -rh 的含义
> - `-r`：逆序（从大到小）
> - `-h`：按人类可读数字排序（能识别 K、M、G 后缀，而非字母序）
>
> 如果没有 `-h`，"45G" 会被排到 "8.5G" 前面（按字母序 '4' < '8'），这显然是错的。

### 递归查找所有超过指定大小的文件

配合 `find` 可以直接定位大文件而非目录：

```bash
# 查找 /var 下大于 500MB 的文件
find /var -type f -size +500M -exec ls -lh {} \; 2>/dev/null

# 更高效的方式：仅列出大小和路径
find /var -type f -size +500M -exec du -h {} \; 2>/dev/null | sort -rh
```

### du 和 df 的数据为什么不一致

偶尔会遇到 `du -sh /data` 显示用了 500G，但 `df -h /data` 显示用了 800G 的情况。差异通常来自：

1. **已删除但仍在被占用的文件**：某个进程打开了一个大文件，删除了它但未释放文件句柄。`df` 能看到实际占用的空间，而 `du` 算不到已删除的文件。
2. **挂载点隐藏**：如果 `/data` 下还有子挂载点（如 `/data/nfs`），`du` 默认不会跨文件系统统计。

> [!warning] 定位"已删除但未释放"的文件
> 这是磁盘排查的经典场景——`df` 显示空间不足，但 `du` 加总远小于 `df`。
> ```bash
> # 找出已被删除但仍在被进程占用的文件
> sudo lsof | grep deleted
> 
> # 或者针对特定挂载点
> sudo lsof +L1 /data
> ```
> 找到后重启对应进程或 `> /proc/PID/fd/FD` 清空文件内容，空间就会释放。

---

## 7.3 查看块设备：lsblk

`lsblk`（list block devices）以树状结构列出系统中的所有块设备。在你连接一块新硬盘、插上 U 盘或需要了解磁盘拓扑时，这是第一个使用的命令。

### 基本用法

```bash
lsblk                     # 默认树状视图
lsblk -f                  # 显示文件系统类型和 UUID（最常用）
lsblk -l                  # 列表视图（非树状）
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT,UUID  # 自定义输出列
```

**输出示例**：
```bash
$ lsblk -f
NAME   FSTYPE LABEL   UUID                                 MOUNTPOINT
sda
├─sda1 ext4           a1b2c3d4-...                         /
├─sda2 ext4           e5f6g7h8-...                         /home
└─sda3 swap           i9j0k1l2-...                         [SWAP]
sdb
└─sdb1 ext4   data    m3n4o5p6-...                         /data
nvme0n1
└─nvme0n1p1 ext4           q7r8s9t0-...                    /mnt/nvme
```

树状结构清晰展示了设备之间的父子关系：

| 层级 | 含义 |
|------|------|
| `sda` | 物理磁盘（父设备） |
| `sda1`, `sda2`, `sda3` | 磁盘上的分区（子设备） |
| `nvme0n1` | NVMe 固态硬盘 |
| `nvme0n1p1` | NVMe 硬盘上的分区 |

> [!tip] 设备命名规则
> - `sd` 开头：SATA/SAS/SCSI 磁盘（sda、sdb、sdc...）
> - `nvme` 开头：NVMe 固态硬盘（nvme0n1、nvme1n1...）
> - `vd` 开头：虚拟磁盘（常见于云服务器和虚拟机）
> - `hd` 开头：老式 IDE 磁盘（基本已淘汰）

### blkid — 查看块设备属性

`blkid` 专注于显示块设备的属性信息（UUID、文件系统类型、LABEL 等），适合脚本解析：

```bash
blkid                      # 查看所有块设备属性
blkid /dev/sdb1            # 查看指定分区
blkid -o value -s UUID /dev/sdb1   # 只输出 UUID 值（脚本友好）
```

**输出示例**：
```bash
$ blkid
/dev/sda1: UUID="a1b2c3d4-..." BLOCK_SIZE="4096" TYPE="ext4" PARTUUID="abc..."
/dev/sda2: UUID="e5f6g7h8-..." BLOCK_SIZE="4096" TYPE="ext4" PARTUUID="def..."
/dev/sdb1: LABEL="data" UUID="m3n4o5p6-..." BLOCK_SIZE="4096" TYPE="ext4" PARTUUID="ghi..."
```

UUID（Universally Unique Identifier）是文件系统的全局唯一标识符。在 `/etc/fstab` 中通过 UUID 引用分区比使用设备名（如 `/dev/sdb1`）更可靠，因为设备名可能因硬件顺序变化而改变，而 UUID 是固定的。

---

## 7.4 磁盘分区：fdisk

当你添加了一块新硬盘，第一步就是对它进行分区。`fdisk` 是最经典的分区工具。

> [!warning] 分区操作有风险
> `fdisk` 是**破坏性操作**。操作前务必确认目标磁盘：
> 1. 用 `lsblk` 确认设备名
> 2. 确认没有重要数据
> 3. 建议在虚拟机或测试环境中练习

### 查看分区表

```bash
sudo fdisk -l                    # 列出所有磁盘的分区表
sudo fdisk -l /dev/sdb           # 只看指定磁盘
```

**输出示例**：
```bash
$ sudo fdisk -l /dev/sdb
Disk /dev/sdb: 1 TiB, 1099511627776 bytes, 2147483648 sectors
Disk model: VBOX HARDDISK
Units: sectors of 1 * 512 = 512 bytes
Sector size (logical/physical): 512 bytes / 512 bytes
I/O size (minimum/optimal): 512 bytes / 512 bytes
Disklabel type: gpt

Device     Start       End   Sectors   Size Type
/dev/sdb1   2048 2147483647 2147481600  1024G Linux filesystem
```

### 交互式分区操作

```bash
sudo fdisk /dev/sdb              # 进入交互模式
```

常用交互命令（在 `fdisk` 提示符下输入）：

| 命令 | 功能 |
|------|------|
| `m` | 显示帮助 |
| `p` | 打印当前分区表 |
| `n` | 创建新分区 |
| `d` | 删除分区 |
| `t` | 修改分区类型 |
| `w` | 写入并退出（**确认无误后才执行**） |
| `q` | 不保存退出 |

> [!example] 创建一个新分区的完整流程
> ```bash
> # 1. 确认设备
> $ lsblk
> sdb                       8:16   0   1T  0 disk
> 
> # 2. 进入 fdisk
> $ sudo fdisk /dev/sdb
> 
> Command (m for help): n           # 创建新分区
> Partition number (1-128, default 1): 1
> First sector (2048-2147483647, default 2048): [直接回车]
> Last sector: [直接回车，使用全部空间]
> 
> Created a new partition 1 of type 'Linux filesystem' and of size 1 TiB.
> 
> Command (m for help): p           # 确认分区表
> 
> Command (m for help): w           # 写入分区表并退出
> The partition table has been altered.
> Calling ioctl() to re-read partition table.
> Syncing disks.
> 
> # 3. 验证
> $ lsblk /dev/sdb
> sdb                       8:16   0   1T  0 disk
> └─sdb1                    8:17   0   1T  0 part
> ```

### parted — 处理 2TB 以上的磁盘

对于 GPT 分区表或 2TB 以上的磁盘，`fdisk` 也能处理，但 `parted` 在脚本化和大容量磁盘场景下更常用：

```bash
# 创建 GPT 分区表（-s 静默模式，无交互）
sudo parted /dev/sdc mklabel gpt

# 创建分区（从 0% 到 100% 使用全部空间）
sudo parted /dev/sdc mkpart primary 0% 100%

# 查看分区表
sudo parted /dev/sdc print
```

> [!tip] MBR vs GPT
> | 特性 | MBR（传统） | GPT（现代） |
> |------|:---:|:---:|
> | 最大磁盘容量 | 2TB | 约 9.4ZB |
> | 最大主分区数 | 4 | 128 |
> | 分区表备份 | 无 | 磁盘头和尾各存一份 |
> | 兼容性 | 所有系统 | 需 UEFI 支持 |
>
> 新磁盘建议一律使用 GPT。如果磁盘是用于老旧的 BIOS 启动系统，可能需要 MBR。

---

## 7.5 格式化文件系统：mkfs

分区创建完成后，还需要在上面创建文件系统（即格式化），才能存储文件。

### 基本用法

```bash
# 格式化为 ext4（最通用的 Linux 文件系统）
sudo mkfs.ext4 /dev/sdb1

# 格式化为 xfs（适合大文件和高并发场景）
sudo mkfs.xfs /dev/sdb1

# 创建时指定卷标（方便识别）
sudo mkfs.ext4 -L data /dev/sdb1

# 格式化时跳过确认（脚本中使用）
sudo mkfs.ext4 -F /dev/sdb1
```

**输出示例**：
```bash
$ sudo mkfs.ext4 -L data /dev/sdb1
mke2fs 1.46.5 (30-Dec-2021)
Creating filesystem with 268435456 4k blocks and 67108864 inodes
Filesystem UUID: m3n4o5p6-...
Superblock backups stored on blocks:
    32768, 98304, 163840, 229376, 294912, 819200, 884736, ...
Allocating group tables: done
Writing inode tables: done
Creating journal (262144 blocks): done
Writing superblocks and filesystem accounting information: done
```

### 常用文件系统对比

| 文件系统 | 格式命令 | 适用场景 | 最大文件 | 最大分区 |
|----------|----------|----------|----------|----------|
| ext4 | `mkfs.ext4` | 通用场景，最兼容 | 16TB | 1EB |
| xfs | `mkfs.xfs` | 大文件、高并发 | 8EB | 8EB |
| btrfs | `mkfs.btrfs` | 快照、压缩、校验 | 16EB | 16EB |
| ntfs | `mkfs.ntfs` | 与 Windows 交换数据 | 16EB | 256TB |
| vfat | `mkfs.vfat` | U 盘、ESP 分区 | 4GB | 2TB |

> [!tip] 如何选择文件系统
> - **不确定时选 ext4**：它是 Linux 的默认文件系统，稳定、成熟、兼容性最好
> - **大文件存储（如视频、数据库）选 xfs**：在并行 I/O 和大文件处理上性能更优
> - **需要快照/压缩功能选 btrfs**：功能丰富但复杂度更高
> - **要和 Windows 共用选 ntfs**：Linux 支持读写 NTFS

> [!warning] 格式化 = 清空数据
> `mkfs` 会覆盖分区上的所有数据。执行前务必确认设备名是否正确。一个常见的代价高昂的错误：
> ```bash
> # 悲剧：本意是格式化 /dev/sdb1，手误写成 /dev/sda1（系统盘！）
> sudo mkfs.ext4 /dev/sda1   # 系统瞬间崩溃
> ```
> **对策**：格式化前每次都执行 `lsblk` 和 `blkid` 双重确认。

---

## 7.6 挂载与卸载：mount / umount

格式化完成后，你需要把文件系统"挂载"到某个目录下才能访问。挂载是 Linux 文件系统的核心概念——物理上存储设备的文件通过挂载点和目录树建立关联。

### mount — 挂载

```bash
# 基本挂载
sudo mount /dev/sdb1 /mnt/data

# 指定文件系统类型（通常自动检测，大部分场景不需要加 -t）
sudo mount -t ext4 /dev/sdb1 /mnt/data

# 挂载时指定选项
sudo mount -o rw,noatime /dev/sdb1 /mnt/data
```

### umount — 卸载

```bash
# 通过挂载点卸载（推荐）
sudo umount /mnt/data

# 通过设备文件卸载
sudo umount /dev/sdb1

# 如果设备繁忙，强制卸载（慎用）
sudo umount -f /mnt/data
```

> [!warning] umount: target is busy
> 卸载时最常见的错误：
> ```bash
> $ sudo umount /mnt/data
> umount: /mnt/data: target is busy.
> ```
> 原因是有进程正在使用该挂载点下的文件或目录。排查方法：
> ```bash
> # 找出正在使用该挂载点的进程
> sudo lsof /mnt/data
> 
> # 或者用 fuser
> sudo fuser -v /mnt/data
> 
> # 杀掉占用进程（谨慎）
> sudo fuser -km /mnt/data
> 
> # 或使用懒卸载（等待所有占用结束后自动卸载）
> sudo umount -l /mnt/data
> ```

### 配置开机自动挂载：/etc/fstab

每次重启后手动挂载显然不现实。`/etc/fstab` 文件定义了系统启动时自动挂载的文件系统。

**/etc/fstab 文件格式**：
```
<设备>        <挂载点>  <文件系统>  <挂载选项>  <dump>  <pass>
UUID=xxx      /         ext4        defaults    0       1
UUID=yyy      /home     ext4        defaults    0       2
UUID=zzz      /data     ext4        defaults    0       0
//nas/share   /mnt/nfs  nfs4        defaults    0       0
```

每列说明：

| 列 | 含义 | 示例 |
|----|------|------|
| 设备 | 分区设备或 UUID | `UUID="m3n4o5p6-..."` 或 `/dev/sdb1` |
| 挂载点 | 挂载到的目录 | `/data` |
| 文件系统 | 文件系统类型 | `ext4`、`xfs`、`nfs4` |
| 挂载选项 | 挂载参数 | `defaults`、`noatime` 等 |
| dump | 是否备份（0=不备份） | 通常为 `0` |
| pass | 开机检查顺序（0=不检查, 1=根分区, 2=其他） | `0` |

> [!example] 添加新磁盘到 /etc/fstab
> ```bash
> # 1. 获取新分区的 UUID
> $ sudo blkid /dev/sdb1
> /dev/sdb1: LABEL="data" UUID="m3n4o5p6-..." TYPE="ext4"
> 
> # 2. 创建挂载点
> $ sudo mkdir -p /data
> 
> # 3. 添加到 /etc/fstab（建议用 UUID 而非设备名）
> $ echo 'UUID=m3n4o5p6-...  /data  ext4  defaults  0  0' | sudo tee -a /etc/fstab
> 
> # 4. 验证 fstab 配置（无需重启即可测试）
> $ sudo mount -a
> # 如果没有输出，说明配置正确（有错误会直接报错）
> 
> # 5. 确认已挂载
> $ df -h /data
> Filesystem      Size  Used Avail Use% Mounted on
> /dev/sdb1       1.0T   89M 1014G   1% /data
> ```

> [!tip] 为什么用 UUID 而不是 /dev/sdb1
> 设备名（`/dev/sdb1`）由内核按检测顺序分配。如果：
> - 增加了新硬盘
> - 硬盘的 SATA 接口插拔顺序改变
> - 从一台机器移到另一台
>
> 设备名可能变化。而 UUID 是文件系统创建时生成的唯一标识，永不改变。在 `/etc/fstab` 中使用 UUID，磁盘顺序变化后系统仍然能正确挂载。

### 常用挂载选项

| 选项 | 作用 | 适用场景 |
|------|------|----------|
| `defaults` | `rw, suid, dev, exec, auto, nouser, async` | 通用场景 |
| `noatime` | 不更新访问时间，减少写操作 | 日志服务器、数据库存储 |
| `noexec` | 禁止在该分区执行程序 | `/tmp`、`/var/tmp` 等安全敏感目录 |
| `nosuid` | 忽略 SUID 位 | 非系统分区 |
| `ro` | 只读挂载 | 备份光盘、恢复维护 |
| `size=2G` | 设置 tmpfs 大小限制 | `/tmp` 等内存文件系统 |

> [!example] 安全加固：将 /tmp 改为 noexec
> ```bash
> # 编辑 /etc/fstab，将 /tmp 行改为：
> tmpfs   /tmp   tmpfs   defaults,noexec,nosuid,size=2G   0   0
> ```
> 这样即使有恶意程序下载到 `/tmp`，也无法执行。此配置在安全加固场景中很常见。

---

## 7.7 管理交换分区：swap

交换分区（swap）是磁盘上划出来作为"虚拟内存"的区域。当系统物理内存不足时，将不活跃的内存页换出到磁盘。

### 查看 swap

```bash
swapon --show              # 查看当前启用的 swap
free -h                    # 查看内存和 swap 使用情况
```

**输出示例**：
```bash
$ swapon --show
NAME      TYPE  SIZE USED PRIO
/dev/sda3 partition  8G   0K   -2

$ free -h
              total        used        free      shared  buff/cache   available
Mem:           31Gi        15Gi        12Gi       2.1Gi       4.0Gi        14Gi
Swap:         8.0Gi          0B       8.0Gi
```

### 创建 swap 文件（推荐方式）

相比 swap 分区，swap 文件更灵活，无需重新分区：

```bash
# 1. 创建一个 2GB 的 swap 文件
sudo dd if=/dev/zero of=/swapfile bs=1M count=2048 status=progress

# 2. 设置正确权限（swap 文件必须仅 root 可读写）
sudo chmod 600 /swapfile

# 3. 格式化为 swap 格式
sudo mkswap /swapfile

# 4. 启用 swap 文件
sudo swapon /swapfile

# 5. 验证
sudo swapon --show
```

### 启用/禁用 swap

```bash
sudo swapon /dev/sda3       # 启用指定 swap 分区
sudo swapoff /dev/sda3      # 禁用指定 swap 分区
sudo swapoff -a             # 禁用所有 swap
sudo swapon -a              # 启用 /etc/fstab 中所有 swap
```

添加到 `/etc/fstab` 实现开机自动启用：

```
/swapfile  none  swap  defaults  0  0
```

> [!tip] 何时需要 swap
> - 内存较小的服务器（< 4GB）：建议配置 swap 防止 OOM
> - 内存充足的服务器（> 16GB）：swap 主要用于应对突发峰值
> - 数据库服务器：通常不建议使用 swap（会严重影响性能），应配置足够的物理内存
> - 容器的宿主机：建议保留少量 swap 作为安全垫

---

## 7.8 实战：磁盘空间告警排查流程

当收到磁盘空间告警（如根分区使用率超过 90%），以下排查流程可以帮你快速定位问题并恢复。

### 第 1 步：确认告警范围

```bash
# 查看所有分区的使用情况
df -h

# 只看根分区
df -h /

# 如果怀疑 inode 问题
df -i /
```

**预期输出**：确认哪个分区吃紧。可能是根分区 `/`，也可能是 `/var`、`/home`、`/data` 等。

### 第 2 步：定位大目录

```bash
# 从根分区开始逐层定位
cd /
sudo du -sh ./* 2>/dev/null | sort -rh | head -10
```

**预期输出**：
```bash
45G     /var
32G     /home
12G     /usr
8.5G    /opt
```

看到 `/var` 最大，进入下一步。

### 第 3 步：逐层深入

```bash
# 深入最大目录
sudo du -h --max-depth=1 /var | sort -rh | head -10
```

**预期输出**：
```bash
30G     /var/log
8.5G    /var/lib
3.2G    /var/cache
1.8G    /var/tmp
```

发现 `/var/log` 最大，继续深入：

```bash
sudo du -h --max-depth=1 /var/log | sort -rh | head -10
```

### 第 4 步：确认具体问题

| 告警类型 | 表现 | 典型原因 |
|----------|------|----------|
| 日志膨胀 | `/var/log` 下某个日志文件特别大 | Nginx 访问日志未轮转、应用疯狂打日志 |
| 容器镜像堆积 | `/var/lib/docker` 占用大量空间 | 未清理的旧镜像和停止的容器 |
| 缓存文件 | `/var/cache` 或 `/tmp` 占用过高 | 包管理器缓存、临时构建文件 |
| 已删除未释放 | `df` 显示高但 `du` 加总对不上 | 进程持有已删除文件的句柄 |

### 第 5 步：执行清理

**场景 A：日志文件过大**
```bash
# 查看具体哪个日志文件最大
sudo ls -lhS /var/log/*.log | head -5

# 安全清空（使用 truncate，不要 rm 后重启服务）
sudo truncate -s 0 /var/log/nginx/access.log

# 或使用 logrotate 手动轮转
sudo logrotate -f /etc/logrotate.d/nginx
```

> [!tip] 为什么用 truncate 而不是 rm
> ```bash
> # 错误做法
> sudo rm /var/log/nginx/access.log       # 删除后 nginx 仍持有句柄，空间不释放
> sudo systemctl restart nginx            # 重启才能释放，但会造成服务中断
> 
> # 正确做法
> sudo truncate -s 0 /var/log/nginx/access.log  # 清空内容，句柄不受影响
> # 服务无需重启，空间立即释放
> ```

**场景 B：Docker 占用大量空间**
```bash
# 查看 Docker 磁盘使用情况
docker system df

# 清理未使用的容器、镜像、网络
docker system prune -a -f

# 或更精确的清理
docker image prune -a      # 清理未被使用的镜像
docker container prune     # 清理已停止的容器
docker volume prune        # 清理未被使用的卷
```

**场景 C：包管理器缓存**
```bash
# apt 缓存
sudo apt clean                        # 清空 /var/cache/apt/archives
sudo apt autoremove                   # 清理不再需要的依赖

# yum/dnf 缓存（CentOS/RHEL/Fedora）
sudo yum clean all
sudo dnf clean all
```

**场景 D：已删除但未释放的文件**
```bash
# 定位占用进程
sudo lsof /var/log | grep deleted
# 或针对整个根分区
sudo lsof +L1 /

# 确认后，要么重启进程，要么 > 文件描述符
sudo systemctl restart nginx    # 重启服务
# 或直接清空 proc 文件系统中的 fd
# > /proc/PID/fd/FD             # 高风险操作，需确定文件
```

### 第 6 步：预防复发

```bash
# 1. 检查 logrotate 配置是否正常
sudo logrotate -d /etc/logrotate.d/nginx   # dry-run 模式

# 2. 设置日志保留策略（编辑 /etc/logrotate.d/nginx）
```

**示例 logrotate 配置**：
```
/var/log/nginx/*.log {
    daily           # 每天轮转
    rotate 7        # 保留 7 份
    compress        # 压缩旧日志
    delaycompress   # 延迟一天压缩
    missingok       # 日志文件不存在时不报错
    notifempty      # 空文件不轮转
    postrotate
        service nginx reload > /dev/null 2>&1 || true
    endscript
}
```

### 排查流程速查

```bash
# 一行命令快速排查（从根分区下找出最大的 5 个目录）
df -h / && echo "---" && sudo du -sh /* 2>/dev/null | sort -rh | head -5
```

> [!example] 完整排查脚本示例
> ```bash
> #!/bin/bash
> # 磁盘空间告警排查脚本
> 
> ALERT_THRESHOLD=80
> 
> echo "=== 磁盘使用率概览 ==="
> df -h | awk -v threshold=$ALERT_THRESHOLD 'NR>1 && $5+0 > threshold {print "⚠️ " $0}'
> 
> echo ""
> echo "=== 根分区最大目录 Top 10 ==="
> sudo du -sh /* 2>/dev/null | sort -rh | head -10
> 
> echo ""
> echo "=== 检查已删除但未释放的文件 ==="
> deleted_count=$(sudo lsof +L1 / 2>/dev/null | wc -l)
> if [ $deleted_count -gt 0 ]; then
>     echo "⚠️ 发现 $deleted_count 个已删除但未释放的文件"
>     sudo lsof +L1 / 2>/dev/null | head -10
> else
>     echo "✓ 未发现"
> fi
> 
> echo ""
> echo "=== 检查 inode 使用率 ==="
> df -i | awk 'NR>1 && $5+0 > 90 {print "⚠️ " $0}'
> ```

---

## 本章总结

- **df -h** 是检查磁盘空间的第一命令，用于查看整个文件系统的使用概览；**df -i** 检查 inode 是否耗尽
- **du -sh** 统计目录总大小，**du -sh \* | sort -rh** 找出最大的子目录，适用于精准定位空间占用源头
- **lsblk -f** 以树状结构查看块设备，支持显示文件系统类型和 UUID，是新磁盘场景下的**第一个命令**
- **fdisk** 用于磁盘分区操作，交互模式中输入 `m` 查看帮助、`n` 新建分区、`w` 保存写入
- **mkfs.ext4 / mkfs.xfs** 在分区上创建文件系统，格式化前务必用 `lsblk` 和 `blkid` 双重确认设备名
- **mount** 挂载文件系统到目录，**umount** 卸载；使用 UUID 配置 `/etc/fstab` 实现开机自动挂载
- **磁盘告警排查六步走**：确认范围 → 定位大目录 → 逐层深入 → 确认问题 → 执行清理 → 预防复发

## 下一步

掌握了磁盘管理的核心操作后，第八章将转向 **软件包管理**，学习如何在 Debian/Ubuntu、Red Hat 系、Arch Linux 等不同发行版中进行软件安装、更新和卸载，以及如何处理常见的依赖问题和换源配置。

> [[linux/linux常用命令/Linux 用户管理|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 软件包管理|下一篇 →]]
