# ai-usage

如果你没有使用 AI，可以写：

> 本次没有使用 AI。

如果你使用了 AI，可以简单记录：

## AI 使用记录

- **我问了什么**：如何实现 protocol.py 中的 ECHO、UPPER、ADD 命令

- **AI 给了什么建议**：
  - ECHO：返回命令后面的所有文本，使用 `" ".join(parts[1:])`
  - UPPER：返回大写文本，添加 `.upper()`
  - ADD：解析两个整数并返回和，需要处理参数错误情况
  - 错误消息统一为 `"ERROR invalid arguments"`

- **我有没有采纳**：部分采纳

- **我是怎么验证的**：
  - 运行 `pytest tests/test_protocol.py -v`
  - 7 个测试全部通过 ✅
  - 手动启动服务端和客户端测试交互正常