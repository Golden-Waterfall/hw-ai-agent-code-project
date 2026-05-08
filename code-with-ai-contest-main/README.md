# 5G信号可视化看板

## 项目简介

本项目是"Code with AI"海选赛的作品，使用 Streamlit 构建 5G 信号数据可视化看板。通过交互式地图和图表，直观展示基站信号覆盖情况、频段分布和终端类型统计。

## 功能特性

### 基础功能
- **数据加载**：使用 pandas 读取 signal_samples.csv 数据文件
- **信号热力地图**：交互式地图展示所有信号采样点，根据 RSRP 信号强度动态着色
  - 🟢 绿色：强信号（RSRP ≥ -90 dBm）
  - 🟡 黄色：中信号（-110 < RSRP < -90 dBm）
  - 🔴 红色：弱信号（RSRP ≤ -110 dBm）
- **数据概览图表**：
  - 各频段基站数量统计柱状图
  - 终端类型占比柱状图
- **数据统计概览**：显示总数据点数、平均 RSRP、平均 SINR、平均下载速率

### 进阶功能
- **侧边栏联动筛选**：
  - 频段筛选（全部/n28/n78/n41）
  - 终端类型筛选（全部/Smartphone/CPE/IoT）
  - RSRP 范围滑动条筛选
  - 所有筛选器实时联动更新地图和图表
- **交互式地图悬停提示**：显示小区ID、频段、RSRP、SINR、终端类型、下载速率等详细信息

## 安装与运行

### 环境要求
- Python 3.8+
- 推荐使用虚拟环境

### 安装步骤

1. 创建并激活虚拟环境：
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

2. 安装依赖包：
```bash
pip install -r requirements.txt
```

3. 运行应用：
```bash
streamlit run app.py
```

浏览器将自动打开 http://localhost:8501

## 项目结构

```
.
├── app.py              # Streamlit 应用主文件
├── data/
│   └── signal_samples.csv    # 5G 信号数据
├── requirements.txt     # Python 依赖包列表
├── README.md            # 项目说明文档
├── AI_PROMPTS.md        # AI Agent 交互日志
├── screenshots/         # 应用运行截图
└── venv/                # Python 虚拟环境
```

## 数据说明

signal_samples.csv 包含以下字段：

| 字段名 | 说明 |
|--------|------|
| Latitude | 纬度 |
| Longitude | 经度 |
| CellID | 小区ID |
| Band | 频段（n28/n78/n41） |
| RSRP_dBm | 参考信号接收功率（dBm） |
| SINR_dB | 信号与干扰加噪声比（dB） |
| TerminalType | 终端类型（Smartphone/CPE/IoT） |
| Download_Mbps | 下载速率（Mbps） |

## 技术栈

- **Streamlit**：Web 应用框架
- **Pandas**：数据处理
- **PyDeck**：交互式地图可视化
- **NumPy**：数值计算

## 参赛信息

- 赛事："Code with AI" 海选赛 - 5G 信号可视化看板挑战
- 标签：`basic-done`（基础关卡完成）、`advanced-done`（进阶关卡完成）

## 许可证

本项目仅用于参加"Code with AI"海选赛。
