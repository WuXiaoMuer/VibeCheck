# VibeCheck 🔍

**VibeCheck** 是一个代码审查提示词模板，可配合任何 AI 工具使用。它能自动扫描多语言代码中的语法错误、逻辑漏洞、安全隐患、风格问题、重复代码和性能瓶颈，并输出分级修复报告。

## 使用方法

将 [`skill/SKILL.md`](skill/SKILL.md) 的内容作为 System Prompt 提供给 AI，然后粘贴代码即可。

```
/vibe
粘贴你的代码...
```

或者直接：

```
检查这段代码
粘贴你的代码...
```

## 支持的语言

| 语言 | 检查重点 |
|------|---------|
| **Python** | PEP 8、类型提示、裸 except、可变默认参数、危险函数（`eval`/`pickle` 等） |
| **JavaScript / TypeScript** | ESLint 规范、`===`、未处理 Promise、`any` 滥用、XSS |
| **Go** | `gofmt`、err 处理、goroutine/channel 泄漏 |
| **Rust** | `unsafe`、`unwrap`、生命周期、所有权、panic 路径 |
| **Solidity** | 重入攻击、未检查调用、整数溢出、`tx.origin` |
| **Java / C#** | 资源释放、空指针、并发、字符串拼接 |
| **Kotlin** | 空安全破坏（`!!`）、协程泄漏、`GlobalScope` / `runBlocking` |
| **Swift / Objective-C** | 强制解包、`try!`、Block/闭包循环引用、内存管理 |
| **Dart / Flutter** | 未 await 的 Future、setState after dispose、Controller 未 dispose |
| **Scala** | `Option`/`null` 混用、可变集合、Future 失败未处理 |
| **Lua** | 全局变量污染、`nil`/`#` 语义陷阱、未 `pcall` |
| **R** | 向量化替代循环、因子陷阱、rbind 循环性能 |
| **C / C++** | 缓冲区溢出、内存管理、未定义行为 |
| **Ruby / PHP** | 注入、XSS、弱类型比较、参数校验 |
| **Bash / SQL** | 命令注入、word splitting、N+1 查询、缺失索引 |

> 未列出的语言也可审查：skill 内置"通用跨语言检查项"兜底规则（ReDoS、浮点算钱、时区、敏感信息泄漏、off-by-one 等），会按该语言官方风格指南审查而不是拒绝。

## 报告格式

```
🔍 审查概览 → 语言 / 行数 / 评分 / 问题统计
🔴 严重问题 → 安全漏洞 / 逻辑错误（行号 + 修复方案）
🟡 警告     → 命名 / 风格 / 可读性（行号 + 修复方案）
🔵 优化建议 → 性能 / 简化 / 最佳实践（行号 + 修复方案）
✅ 修复后代码（可选）
```

## 快速命令

| 触发 | 功能 |
|------|------|
| `/vibe` | 完整审查 |
| `/vibe security` | 仅安全问题 |
| `/vibe perf` | 仅性能问题 |
| `/vibe fix` | 自动输出修复代码 |
| `/vibe rate` | 仅输出评分 |
| `/vibe full` | 完整审查 + 输出修复后完整代码 |
| `/vibe diff` | 只审查 diff / PR 的变更行 |
| `/vibe explain` | 只解释代码，不做审查 |

## 项目结构

```
VibeCheck/
├── README.md              # 项目说明
├── skill/
│   └── SKILL.md           # 审查提示词模板（核心）
├── examples/              # 测试用例
│   ├── bad-python.py      # 有问题的 Python 代码
│   ├── bad-js.js          # 有问题的 JS 代码
│   ├── bad-solidity.sol   # 有问题的 Solidity 代码
│   └── clean-code.py      # 干净代码示例
└── .gitignore
```

## 预览效果

将 [`skill/SKILL.md`](skill/SKILL.md) 作为 System Prompt 提供给 AI，然后粘贴 `examples/bad-python.py` 的内容，输出效果：

```
## 🔍 审查概览
- **语言**：Python
- **行数**：42
- **评分**：3/10（2.5/10）
- 🔴 严重问题：2 处 | 🟡 警告：3 处 | 🔵 建议：1 处
```

## 使用场景

- **Code Review** — 提交 PR 前快速自检
- **学习辅助** — 检查自己写的代码质量
- **安全审计** — 发现潜在的安全漏洞
- **入职培训** — 帮助新人建立代码规范意识

## 许可

MIT License
