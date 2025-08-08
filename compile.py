
import os
import subprocess

# 定义源代码、测试数据和可执行文件的目录
CODES_DIR = 'codes'
PROBLEMS_DIR = 'problems'
BIN_DIR = 'bin'

# 确保所有必需的目录都存在
os.makedirs(CODES_DIR, exist_ok=True)
os.makedirs(PROBLEMS_DIR, exist_ok=True)
os.makedirs(BIN_DIR, exist_ok=True)

def compile_all():
    """
    编译 codes 目录下的所有 C++ 文件，并将可执行文件放入 bin 目录。
    """
    print("开始编译所有 C++ 文件...")
    
    # 获取所有 cpp 文件
    try:
        cpp_files = [f for f in os.listdir(CODES_DIR) if f.endswith('.cpp')]
    except FileNotFoundError:
        print(f"错误: 'codes' 目录不存在。请创建该目录并放入 C++ 文件。")
        return

    if not cpp_files:
        print("在 'codes' 目录下没有找到 .cpp 文件。")
        return

    # 编译每一个文件
    for filename in cpp_files:
        source_path = os.path.join(CODES_DIR, filename)
        executable_name = os.path.splitext(filename)[0]
        executable_path = os.path.join(BIN_DIR, executable_name)
        
        compile_command = ['g++', source_path, '-o', executable_path, '-std=c++17']
        
        print(f"正在编译 {filename}...")
        
        result = subprocess.run(compile_command, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"  -> 成功: {filename} -> {executable_path}")
        else:
            print(f"  -> 失败: {filename}")
            print(f"     错误信息:\n{result.stderr}")

    print("\n编译完成。")

if __name__ == '__main__':
    # 模拟创建一些文件用于测试
    if not os.listdir(CODES_DIR):
        print("为演示目的，创建示例 C++ 文件...")
        with open(os.path.join(CODES_DIR, 'solution1.cpp'), 'w') as f:
            f.write("""
#include <iostream>
int main() { int a, b; std::cin >> a >> b; std::cout << a + b << std::endl; return 0; }
            """)
        with open(os.path.join(CODES_DIR, 'solution2.cpp'), 'w') as f:
            f.write("""
#include <iostream>
int main() { long long a, b; std::cin >> a >> b; std::cout << a * b << std::endl; return 0; }
            """)

    if not os.listdir(PROBLEMS_DIR):
         print("为演示目的，创建示例输入/输出文件...")
         with open(os.path.join(PROBLEMS_DIR, '1.in'), 'w') as f:
             f.write('2 3\n')
         with open(os.path.join(PROBLEMS_DIR, '1.out'), 'w') as f:
             f.write('5\n')
         with open(os.path.join(PROBLEMS_DIR, '2.in'), 'w') as f:
            f.write('7 8\n')
         with open(os.path.join(PROBLEMS_DIR, '2.out'), 'w') as f:
            f.write('56\n')

    compile_all()
