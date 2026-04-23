import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from protocol import handle_message

def test_ping():
    """测试PING命令"""
    assert handle_message("PING") == "PONG"
    assert handle_message("ping") == "PONG"  # 大小写不敏感
    assert handle_message("  PING  ") == "PONG"

def test_echo():
    """测试ECHO命令"""
    assert handle_message("ECHO hello") == "hello"
    assert handle_message("ECHO hello world") == "hello world"
    assert handle_message("ECHO") == ""  # 无参数返回空字符串
    # 修复：多个空格会被压缩为单个空格（因为使用了split()）
    assert handle_message("ECHO   multiple   spaces") == "multiple spaces"

def test_upper():
    """测试UPPER命令"""
    assert handle_message("UPPER hello") == "HELLO"
    assert handle_message("UPPER Hello World") == "HELLO WORLD"
    assert handle_message("UPPER") == ""

def test_add():
    """测试ADD命令"""
    assert handle_message("ADD 2 3") == "5"
    assert handle_message("ADD -5 10") == "5"
    assert handle_message("ADD 0 0") == "0"

def test_errors():
    """测试错误处理"""
    # 空消息
    assert handle_message("") == "ERROR empty message"
    assert handle_message("   ") == "ERROR empty message"
    
    # 未知命令
    assert handle_message("UNKNOWN") == "ERROR unknown command"
    assert handle_message("PONG") == "ERROR unknown command"
    
    # ADD 命令参数错误
    assert handle_message("ADD 2") == "ERROR invalid arguments"
    assert handle_message("ADD 2 3 4") == "ERROR invalid arguments"
    assert handle_message("ADD a b") == "ERROR invalid arguments"

def test_edge_cases():
    """测试边界情况"""
    # 大小写混合
    assert handle_message("EchO hello") == "hello"
    assert handle_message("UpPeR test") == "TEST"
    assert handle_message("AdD 2 3") == "5"
    
    # 多余空格
    assert handle_message("  PING  ") == "PONG"
    assert handle_message("  ECHO  hello  world  ") == "hello world"

if __name__ == "__main__":
    # 本地运行测试
    test_ping()
    test_echo()
    test_upper()
    test_add()
    test_errors()
    test_edge_cases()
    print("✅ 所有测试通过")