# LightStack 扩展索引

[English](README.md) · [格式定义](schema.json) · [示例索引](examples/index.json)

[LightStack](https://github.com/aki-colt/lightstack) 官方[扩展索引](index.json)。从 0.0.2 起，打开「设置 → 主题扩展 → 浏览主题」，即可安装免费的东方 Project 非官方同人主题[白玉楼](https://github.com/aki-colt/lightstack-hakugyokurou-theme)。离线安装可从[主题发行页](https://github.com/aki-colt/lightstack-hakugyokurou-theme/releases/latest)下载主题 ZIP，选择「从 ZIP 安装」。

原生客户端安装在本机，网页端安装在服务端当前账号下。主题与 Lua 来源用同一份索引，按 `Type` 区分。示例数据不供安装。插件、插画和账号数据均留在索引之外。

## 提交与审核

1. 在独立仓库发布版本，保留上一版。安装包、预览图和图标用固定到完整提交的 GitHub Raw 根目录链接，填写文件原始字节的 SHA-256 小写摘要。
2. 通过 PR 更新一条记录，永久保留反向域名 ID、类型和仓库归属。每次变更递增三段式版本，写明作者、功能、权限、更新内容、应用和 API 的兼容范围。版本下界包含，上界排除。
3. 审核归属、资源许可、大小、摘要及隔离试装结果。Lua 来源需另审脚本和网络权限。登记不会授权执行，当前客户端仅安装声明式主题。校验器和工作流变更单独审核。
4. 安装 `jsonschema==4.25.1`，运行 `python -B validate.py` 和 `python -B -m unittest`。CI 离线校验格式、包元信息与历史版本，不访问插件地址。合并前由其他维护者复核。

## 分发

建议给索引设置 ETag 和短缓存。受控本地镜像可以使用同目录文件名，客户端安装前须重新核验摘要。发现问题应及时下架并通知用户，下架不会自动删除已安装内容。禁止提交令牌、带签名参数的链接或个人数据。
