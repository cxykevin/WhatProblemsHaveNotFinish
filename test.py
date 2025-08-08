
import os
import subprocess
from collections import defaultdict

# 定义目录
BIN_DIR = 'bin'
PROBLEMS_DIR = 'problems'
CODES_DIR = 'codes'

def run_tests():
    """
    测试 bin 目录中的每个可执行文件，并将其与 problems 目录中的测试用例进行匹配。
    """
    print("开始运行测试...")

    # 确保目录存在
    if not os.path.exists(BIN_DIR):
        print(f"错误: '{BIN_DIR}' 目录不存在。请先运行 compile.py。")
        return
    if not os.path.exists(PROBLEMS_DIR):
        print(f"错误: '{PROBLEMS_DIR}' 目录不存在。请创建并添加测试数据。")
        return

    # 1. 获取所有可执行文件
    try:
        executables = [f for f in os.listdir(BIN_DIR) if os.path.isfile(os.path.join(BIN_DIR, f))]
    except FileNotFoundError:
        print(f"错误: '{BIN_DIR}' 目录无法访问。")
        return
        
    if not executables:
        print("在 'bin' 目录中没有找到可执行文件。")
        return

    # 2. 获取所有问题编号
    try:
        problem_files = os.listdir(PROBLEMS_DIR)
    except FileNotFoundError:
         print(f"错误: '{PROBLEMS_DIR}' 目录无法访问。")
         return

    problem_ids = sorted(list(set([os.path.splitext(f)[0] for f in problem_files if f.endswith('.in')])))
    
    if not problem_ids:
        print("在 'problems' 目录中没有找到 '.in' 测试文件。")
        return

    print(f"找到可执行文件: {executables}")
    print(f"找到问题: {problem_ids}")
    
    # 3. 运行测试并记录结果
    # cpp_results[cpp_name][problem_id] = True/False
    cpp_results = defaultdict(dict)

    for exec_name in executables:
        cpp_name = exec_name + '.cpp'
        exec_path = os.path.join(BIN_DIR, exec_name)

        print(f"--- 正在测试 {cpp_name} ---")

        for prob_id in problem_ids:
            input_file = os.path.join(PROBLEMS_DIR, f"{prob_id}.in")
            output_file = os.path.join(PROBLEMS_DIR, f"{prob_id}.out")

            if not os.path.exists(output_file):
                print(f"  警告: 找不到 {prob_id}.out，跳过问题 {prob_id}。")
                continue

            with open(input_file, 'r') as f_in, open(output_file, 'r') as f_out:
                input_data = f_in.read()
                expected_output = f_out.read().strip()

            try:
                # 运行程序，设置2秒超时
                result = subprocess.run(
                    [exec_path],
                    input=input_data,
                    capture_output=True,
                    text=True,
                    timeout=2
                )

                if result.returncode != 0:
                    print(f"  -> 问题 {prob_id}: 运行时错误 (Runtime Error)")
                    cpp_results[cpp_name][prob_id] = False
                    continue

                actual_output = '\n'.join([i.strip() for i in str(result.stdout.strip()).split("\n")])

                expected_outputn = '\n'.join([i.strip() for i in str(expected_output.strip()).split("\n")])
                
                if actual_output == expected_outputn:
                    print(f"  -> 问题 {prob_id}: 通过 (Accepted)")
                    cpp_results[cpp_name][prob_id] = True
                else:
                    print(f"  -> 问题 {prob_id}: 答案错误 (Wrong Answer)")
                    cpp_results[cpp_name][prob_id] = False

            except subprocess.TimeoutExpired:
                print(f"  -> 问题 {prob_id}: 超时 (Time Limit Exceeded)")
                cpp_results[cpp_name][prob_id] = False
            except Exception as e:
                print(f"  -> 问题 {prob_id}: 执行时发生未知错误: {e}")
                cpp_results[cpp_name][prob_id] = False

    # 4. 生成并打印报告
    print("\n--- 测试报告 ---")

    # 报告 1: 每个 CPP 文件可能对应的题号
    print("\n[每个源文件可能对应的题号]")
    cpp_to_problems = defaultdict(list)
    for cpp, results in cpp_results.items():
        for prob, passed in results.items():
            if passed:
                cpp_to_problems[cpp].append(prob)
    
    if cpp_to_problems:
        for cpp, probs in cpp_to_problems.items():
            print(f"- {cpp}: {', '.join(probs) if probs else '无'}")
    else:
        print("没有文件通过任何测试。")


    # 报告 2: 每道题可能对应的 CPP 文件
    print("\n[每道题可能对应的源文件]")
    problem_to_cpps = defaultdict(list)
    for cpp, results in cpp_results.items():
        for prob, passed in results.items():
            if passed:
                problem_to_cpps[prob].append(cpp)

    if problem_to_cpps:
        for prob, cpps in problem_to_cpps.items():
            print(f"- 问题 {prob}: {', '.join(cpps) if cpps else '无'}")
    else:
        print("没有测试被任何文件通过。")


if __name__ == '__main__':
    run_tests()
