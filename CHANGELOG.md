## v0.5.0 (2026-12-13)

### Bug Fixes

- **lansend**: 修复路径校验的同前缀目录绕过

### Chores

- **cli**: 简化版本输出
- **cli**: 移除 byk 简写命令

### Features

- **pick**: 新增 --paths 查看持久化路径
- **cli**: lansend/pick/slide 支持 -h 短选项查看帮助

### Performance

- **pick**: 非必要不写盘
- **cli**: 信息类选项不再导入重依赖，子命令改为懒加载

### Refactor

- **cli**: 移除 --paths 并将 pick 持久化迁移到 ~/.fcbyk/pick/
- **cli**: 移除 --init 选项
- **cli**: 移除 alias 子命令与别名支持
- **cli**: 移除 ai 子命令及相关配置
- **cli**: 移除 servers 子命令与后台运行支持

## v0.4.1 (2026-04-20)

### 变更
- 移除 CLI 中的 `--uninstall` / `-uni` 选项

### 原因
在 Windows 平台下，正在运行的可执行文件会被系统锁定，
导致程序无法卸载自身，可能出现卸载失败或残留文件（如 `~package`）。

为保证行为一致性和稳定性，移除了该功能。

## v0.4.0 (Yanked) (2026-04-20)

> [!WARNING]
> ⚠️ This release has been yanked due to issues with the uninstall feature on Windows.
> Please use v0.4.1 instead.

### Bug Fixes

- **pick**: 修复在 daemon 模式下没有输出服务器访问地址信息的问题

### Features

- **lansend**: 恢复单独的下载按钮，更改-nd选项的限制逻辑
- **cli**: 添加初始化和卸载命令选项
- **slide**: 添加自动打开浏览器和禁用选项功能

### Refactor

- 将svc子命令重命名为servers
- 移除不完善的run和get命令

## v0.3.0 (2026-03-28)

### Features

- **pick**: 管理员页面添加抽奖元素管理，普通抽奖页面可添加临时数据
- **pick**: 将管理员登录改为弹窗模式并优化路由逻辑
- **lansend**: 添加多文件选择与压缩下载功能
- **lansend**: 添加上传任务详情面板
- **lansend**: 支持拖拽上传文件夹并自动创建子目录

### Refactor

- **pick**: 重构Pick命令为纯Web抽奖服务
- **run**: 重构scripts命令为run命令并更新相关配置

### Styles

- **ui**: 优化滚动条样式并添加选择禁用

### Bug Fixes

- **lansend**: 修复速度测试弹窗样式问题

## v0.3.0a2 (2026-03-01)

### Refactor

- 重命名 CLI 入口函数为main
- 添加别名命令`byk`


### Features

- 新增 **svc** 子命令，为 web 服务添加后台守护进程支持
- 新增 **config** 子命令，显示应用目录和配置文件路径
- **slide**: 添加扫码登录功能用于本地快速认证
- **scripts**: scripts支持当前目录脚本合并

### Documentation

- 添加所有子命令添加使用文档(草稿)

### BREAKING CHANGE

- 修改 **lansend** 命令行选项名称
- 重命名`cmd`子命令为`scripts`
- 移除 **lansend** 配置持久化相关选项和逻辑
- 移除 GUI 模块及相关支持

## v0.3.0a1 (2026-02-13)

### Refactor

- **pick**: 迁移样式从 SCSS 到 Tailwind CSS
- **slide**: 迁移样式，从 SCSS 到 Tailwind
- **lansend**: 样式从 SCSS 迁移到 Tailwind CSS

### Features

- **cli**: 初始化默认配置文件
- **lansend**: 重构上传功能并集成到文件列表
- **get**: 新增资源获取命令，支持下载和打开官网
- **cmd**: 添加危险命令执行前的检测和确认机制
- **cmd**: 新增可复用命令管理能力
- **alias**: 改进别名添加和显示功能
- **alias**: 支持为多级命令新建别名

### Bug Fixes

- **socket**: 去除前端构建的警告

### Chores

- 更新 commitizen 配置和笔记文档

## v0.2.2 (2026-01-25)

### Features

- **lansend**: 添加局域网网络测速功能
- **ai**: 添加富文本渲染支持

### Bug Fixes

- **lansend**: 修复磁盘根目录分享名称显示问题

### Styles

- **lansend**: 改进前端面包屑的样式和交互体验

## v0.2.1 (2026-01-22)

### Features

- **cli**: 增强CLI界面显示效果并添加rich依赖

### Bug Fixes

- **pick**: 修复移动端元素溢出导致按钮无法点击

### Refactor

- **utils**: 后端提取通用工具函数到独立模块
- **slide**: 统一前后端API响应格式为R对象规范
- **pick**: 提取 mixin 重构样式

### Documentation

- clarify 0.1.x development phase

## v0.2.0 (2026-01-20)

Initial stabilized release.

## 0.1.x (Initial development phase)

These early releases were part of the initial exploration phase.
APIs and behaviors were unstable, and some versions were unpublished
due to critical issues.