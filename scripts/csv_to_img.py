#!/usr/bin/env python3
"""
csv_to_img.py - 将 CSV 文件转换为 PNG 图片，自动检测 X/Y 轴列名。

用法：
    # 批量转换 input/ 目录下所有 CSV，自动检测列名，跳过已存在的图片
    uv run scripts/csv_to_img.py

    # 强制重新转换所有 CSV（覆盖已有图片）
    uv run scripts/csv_to_img.py --force

    # 手动指定 X 轴和 Y 轴的列名
    uv run scripts/csv_to_img.py --xcol Step --ycol Value

    # 自定义输入和输出目录
    uv run scripts/csv_to_img.py --input my_data --output my_figures

    # 组合使用：强制转换 + 自定义目录 + 手动指定列名
    uv run scripts/csv_to_img.py --force --input data --output plots --xcol epoch --ycol loss

说明：
    - 默认情况下，如果 output/ 目录中已存在与 CSV 同名的 PNG 文件，则会跳过该文件。
    - 使用 --force 可忽略已存在的图片，重新生成所有图片。
    - 列名自动检测规则：
        X 轴优先匹配：Step, step, Wall time, epoch, iteration, index, time
        Y 轴优先匹配：Value, value, loss, acc, accuracy, metric, score, reward
    - 若自动检测不符合预期，可使用 --xcol 和 --ycol 手动指定。
"""
import pandas as pd
import matplotlib.pyplot as plt
import os
import argparse

def auto_detect_xy_columns(df):
    """自动检测适合作为 X 轴和 Y 轴的列名"""
    cols = df.columns.tolist()
    x_keywords = ['step', 'wall time', 'epoch', 'iteration', 'index', 'time']
    y_keywords = ['value', 'loss', 'acc', 'accuracy', 'metric', 'score', 'reward']
    
    lower_cols = {c.lower(): c for c in cols}
    
    # 检测 X 列
    x_col = None
    for kw in x_keywords:
        if kw in lower_cols:
            x_col = lower_cols[kw]
            break
    if x_col is None and cols:
        x_col = cols[0]
        print(f"⚠️ 未找到标准 X 轴列名，使用第一列: {x_col}")
    
    # 检测 Y 列
    y_col = None
    for kw in y_keywords:
        if kw in lower_cols:
            y_col = lower_cols[kw]
            break
    if y_col is None:
        if len(cols) >= 2:
            y_col = cols[1]
            print(f"⚠️ 未找到标准 Y 轴列名，使用第二列: {y_col}")
        elif len(cols) == 1:
            y_col = cols[0]
            print(f"⚠️ CSV 只有一列，同时用作 X 和 Y 轴")
        else:
            raise ValueError("CSV 文件没有数据列")
    
    return x_col, y_col

def convert_csv_to_image(csv_path, output_path, x_col=None, y_col=None, title=None):
    """单文件转换，支持自动检测列名"""
    try:
        df = pd.read_csv(csv_path, comment='#')
        
        # 自动检测列名（如果未指定）
        if x_col is None or y_col is None:
            auto_x, auto_y = auto_detect_xy_columns(df)
            x_col = x_col or auto_x
            y_col = y_col or auto_y
        
        if x_col not in df.columns or y_col not in df.columns:
            print(f"❌ 错误: 列 '{x_col}' 或 '{y_col}' 不存在。可用列: {list(df.columns)}")
            return False

        plt.figure(figsize=(12, 6))
        plt.plot(df[x_col], df[y_col], linewidth=2, color='#1f77b4')
        if title is None:
            title = os.path.splitext(os.path.basename(csv_path))[0]
        plt.title(title, fontsize=16)
        plt.xlabel(x_col, fontsize=12)
        plt.ylabel(y_col, fontsize=12)
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"✅ 已保存: {output_path} (X={x_col}, Y={y_col})")
        plt.close()
        return True
    except Exception as e:
        print(f"❌ 处理 {csv_path} 时出错: {e}")
        return False

def batch_convert(input_dir='input', output_dir='output', x_col=None, y_col=None, force=False):
    """批量转换，force=True 时强制重新生成"""
    os.makedirs(output_dir, exist_ok=True)
    csv_files = [f for f in os.listdir(input_dir) if f.endswith('.csv')]
    if not csv_files:
        print(f"⚠️ 在 {input_dir} 中没有找到 CSV 文件")
        return

    converted = 0
    skipped = 0

    for filename in csv_files:
        csv_path = os.path.join(input_dir, filename)
        out_name = os.path.splitext(filename)[0] + '.png'
        out_path = os.path.join(output_dir, out_name)

        if not force and os.path.exists(out_path):
            print(f"⏭️ 跳过已存在: {filename}")
            skipped += 1
            continue

        print(f"📄 处理: {filename}")
        if convert_csv_to_image(csv_path, out_path, x_col, y_col):
            converted += 1

    print(f"🎉 批量转换完成！转换: {converted} 个，跳过: {skipped} 个")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='将 CSV 文件转换为图片（自动检测列名）')
    parser.add_argument('--force', action='store_true', help='强制重新转换所有文件')
    parser.add_argument('--input', default='input', help='输入目录（默认: input）')
    parser.add_argument('--output', default='output', help='输出目录（默认: output）')
    parser.add_argument('--xcol', default=None, help='X轴列名（不指定则自动检测）')
    parser.add_argument('--ycol', default=None, help='Y轴列名（不指定则自动检测）')
    args = parser.parse_args()

    batch_convert(
        input_dir=args.input,
        output_dir=args.output,
        x_col=args.xcol,
        y_col=args.ycol,
        force=args.force
    )