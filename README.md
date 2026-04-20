# csv2img_workplace

将 CSV 文件快速转换为 PNG 图片的工具箱。

## ✨ 功能特性

- 📂 **批量转换** – 自动处理 `input/` 目录下所有 `.csv` 文件
- 🧠 **自动检测列名** – 智能识别 X 轴（Step/epoch/time）和 Y 轴（Value/loss/acc）列
- ⏭️ **跳过已转换** – 默认只转换新增文件，不重复生成已有图片
- 🔄 **强制重新生成** – 使用 `--force` 参数可覆盖已有图片
- 🎨 **高质量输出** – 300 DPI PNG，适合论文或报告
- ⚡ **基于 `uv`** – 快速创建环境，无需手动激活

## 📁 项目结构

```
csv2img_workplace/
├── input/               # 放置待转换的 CSV 文件
├── output/              # 生成的 PNG 图片存放位置
├── scripts/
│   └── csv_to_img.py    # 核心转换脚本
├── pyproject.toml       # uv 项目配置
└── README.md
```

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/你的用户名/csv2img_workplace.git
cd csv2img_workplace
```

### 2. 安装依赖

确保已安装 [uv](https://docs.astral.sh/uv/)，然后运行：

```bash
uv sync
```

或者直接添加依赖（会自动创建虚拟环境）：

```bash
uv add pandas matplotlib
```

### 3. 准备 CSV 文件

将需要转换的 CSV 文件放入 `input/` 目录。  

### 4. 运行转换

```bash
# 转换所有新增 CSV（跳过已有图片）
uv run scripts/csv_to_img.py

# 强制重新转换所有（覆盖已有图片）
uv run scripts/csv_to_img.py --force

# 手动指定列名
uv run scripts/csv_to_img.py --xcol epoch --ycol loss

# 自定义输入/输出目录
uv run scripts/csv_to_img.py --input my_data --output my_plots
```

转换后的图片将保存在 `output/` 目录中，文件名与 CSV 文件相同（扩展名改为 `.png`）。

## 🛠️ 命令行参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--force` | 强制重新转换所有文件（覆盖已有图片） | `False` |
| `--input` | 输入目录（存放 CSV 文件） | `input` |
| `--output` | 输出目录（存放 PNG 图片） | `output` |
| `--xcol` | X 轴列名（不指定则自动检测） | `None`（自动） |
| `--ycol` | Y 轴列名（不指定则自动检测） | `None`（自动） |

### 自动列名检测规则

- **X 轴优先匹配**：`Step`, `step`, `Wall time`, `epoch`, `iteration`, `index`, `time`
- **Y 轴优先匹配**：`Value`, `value`, `loss`, `acc`, `accuracy`, `metric`, `score`, `reward`

如果未找到匹配项，则 X 轴取第一列，Y 轴取第二列（若只有一列则 X、Y 相同）。

## 📦 依赖

- Python ≥ 3.8
- pandas
- matplotlib

所有依赖由 `uv` 自动管理，详见 `pyproject.toml`。

## 🤝 贡献

欢迎提交 Issue 或 Pull Request。

