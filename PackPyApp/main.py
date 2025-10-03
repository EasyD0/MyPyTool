import os
import sys
import shutil
import subprocess
import argparse

def clean_build_files(exe_out_path):
	"""
	删除 PyInstaller 生成的临时文件和目录
	"""
	base_name = os.path.splitext(os.path.basename(exe_out_path))[0]
	build_dir = 'build'
	dist_dir = 'dist'
	spec_file = f'{base_name}.spec'
	# Remove build, dist, spec
	for path in [build_dir, dist_dir, spec_file]:
		if os.path.isdir(path):
			shutil.rmtree(path)
		elif os.path.isfile(path):
			os.remove(path)

def pack_py_to_exe(py_file, exe_out_path, clean=True):
	cmd = [
		'PyInstaller',
		'--onefile',
		'--distpath', os.path.dirname(exe_out_path),
		'--name', os.path.splitext(os.path.basename(exe_out_path))[0],
		py_file
	]
	subprocess.run(cmd, check=True)
	# Clean up build files
	if clean:
		clean_build_files(exe_out_path)

def main():
	parser = argparse.ArgumentParser(description='该程序能将Python文件打包为单个exe文件。')
	parser.add_argument('pyfile', nargs='?', default='./main.py', help='要打包的Python文件, 默认为当前目录下的main.py')
	parser.add_argument('output', nargs='?', help='输出的exe文件路径, 默认在py文件同目录下, 名称与目录名相同')
	parser.add_argument('-c', '--clean', default='y', help='打包后清理临时文件(y/n), 默认y')

	args = parser.parse_args()

	py_file = os.path.abspath(args.pyfile)
	if not os.path.isfile(py_file):
		print(f"Python 文件 {py_file} 不存在.")
		sys.exit(1)

	if args.output:
		exe_out_path = os.path.abspath(args.output)
	else:
		dir_name = os.path.basename(os.path.dirname(py_file))
		exe_name = dir_name + '.exe'
		exe_out_path = os.path.join(os.path.dirname(py_file), exe_name)

	if args.clean.lower() not in ['y', 'n']:
		print("参数 -c/--clean 只能是 y 或 n")
		sys.exit(1)

	if args.clean.lower() == 'y':
		Clean = True
	else:
		Clean = False

	pack_py_to_exe(py_file, exe_out_path, clean=Clean)
	print(f"成功将 {py_file} 打包为 {exe_out_path}")

if __name__ == '__main__':
	main()