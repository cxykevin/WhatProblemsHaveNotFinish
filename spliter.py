
import os

# 定义输入文件和输出目录
input_file = 'datas.txt'
output_dir = 'problems'

# 确保输出目录存在
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# 读取输入文件内容
with open(input_file, 'r') as f:
    content = f.read()

# 按 "---" 分割成多个测试用例
test_cases = content.strip().split('---')

# 遍历每个测试用例
for i, case in enumerate(test_cases):
    if ':::' in case:
        # 按 ":::" 分割输入和输出
        input_data, output_data = case.split(':::', 1)

        # 整理数据，去除多余的空行
        input_data = input_data.strip()
        output_data = output_data.strip()

        # 定义输入和输出文件名
        in_filename = os.path.join(output_dir, f'{i + 1}.in')
        out_filename = os.path.join(output_dir, f'{i + 1}.out')

        # 写入输入文件
        with open(in_filename, 'w') as f_in:
            f_in.write(input_data)
        
        # 写入输出文件
        with open(out_filename, 'w') as f_out:
            f_out.write(output_data)
            
print(f"成功将 {len(test_cases)} 组测试数据分割到 {output_dir} 目录中。")
