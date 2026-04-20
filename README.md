# TCP 协议通信项目

## 项目简介

使用 Python 实现的简单 TCP 协议通信项目，支持基础命令交互。

## 完成内容

- 实现 ECHO 命令：返回输入的文本
- 实现 UPPER 命令：返回大写的文本
- 实现 ADD 命令：返回两整数之和
- 实现 PING 命令：返回 PONG
- 所有测试通过 ✅

## 运行方式

### 1. 创建虚拟环境

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\Activate.ps1  # Windows
2. 安装依赖
bash
pip install -r requirements.txt
3. 启动服务端
bash
python server.py
4. 运行测试
bash
pytest tests/test_protocol.py -v
实现思路
阅读协议要求，理解命令格式

在 protocol.py 中补全命令处理逻辑

运行测试，根据失败信息逐步修复

最终所有测试通过