# AI Agent 交互日志

**团队名称：** [填写你的团队名称]
**成员名单：** [填写成员1, 成员2, 成员3]
**使用的 AI Coding Agent 工具：** Claude Code (GLM-4.7)

---

## 🤖 交互记录导出说明

为了真实反映"Code with AI"的代码构建过程，我们要求参赛选手**直接导出并在此处提交**与 AI Coding Agent 的真实交互记录。

---

## 会话信息
- **日期**：2026年5月8日
- **AI Agent**：Claude Code (GLM-4.7)
- **项目**："Code with AI" 海选赛 - 5G 信号可视化看板

## 交互记录

### 第1轮：项目理解与环境准备

**用户指令**：
```
这个项目是AI编程比赛的项目文件夹，里面有需求说明和需要安装的库，帮我创建虚拟环境并在虚拟环境安装相关库，然后实现该需求
```

**AI 执行**：
1. 查看项目目录结构和需求文档
2. 读取 `README.md` 了解比赛要求
3. 读取 `requirements.txt` 获取依赖列表：streamlit, pandas, pydeck, numpy
4. 读取 `data/signal_samples.csv` 了解数据结构（经纬度、小区ID、频段、信号强度等）

### 第2轮：创建虚拟环境与安装依赖

**AI 执行**：
```bash
python -m venv venv
venv/Scripts/pip install -r requirements.txt
```

**结果**：成功安装所有依赖包（共47个包，包括 streamlit 1.57.0, pandas 3.0.2, pydeck 0.9.2, numpy 2.4.4）

### 第3轮：实现可视化看板

**AI 设计思路**：

#### 基础关卡实现：
1. **数据加载函数**：使用 pandas 读取 CSV 数据
2. **信号颜色映射函数**：根据 RSRP 值返回对应颜色
   - RSRP ≥ -90 dBm → 绿色 [0, 255, 0, 160]
   - RSRP ≤ -110 dBm → 红色 [255, 0, 0, 160]
   - 中间值 → 黄色渐变
3. **地图可视化**：使用 pydeck 的 ScatterplotLayer 展示信号点
4. **统计图表**：
   - 各频段基站数量柱状图
   - 终端类型占比柱状图
5. **数据概览**：显示关键指标

#### 进阶关卡实现：
1. **侧边栏筛选器**：
   - 频段下拉选择
   - 终端类型下拉选择
   - RSRP 范围滑动条
2. **数据过滤逻辑**：根据筛选条件实时过滤数据
3. **交互提示**：地图悬停显示详细信息

### 第4轮：补充参赛材料

**用户提醒**：
```
参赛要求你忽略了一部分，比如按要求提交git和记录agent交互记录
```

**AI 执行**：
1. 检查 git 仓库状态（已存在）
2. 更新 README.md 为最终版项目说明
3. 创建/更新 AI_PROMPTS.md 交互日志文件

## 代码实现要点

### 信号颜色算法
```python
def get_signal_color(rsrp):
    if rsrp >= -90:
        return [0, 255, 0, 160]  # 绿色
    elif rsrp <= -110:
        return [255, 0, 0, 160]  # 红色
    else:
        # 黄色渐变计算
        yellow_value = int(255 * ((rsrp + 110) / 20))
        return [255, 255 - yellow_value, 0, 160]
```

### 地图视图自动定位
```python
view_state = pdk.ViewState(
    latitude=filtered_df['Latitude'].mean(),
    longitude=filtered_df['Longitude'].mean(),
    zoom=11,
    pitch=0,
    bearing=0
)
```

## Git 提交命令

```bash
# 提交代码
git add .
git commit -m "完成5G信号可视化看板（基础关卡+进阶关卡）"

# 创建标签
git tag basic-done
git tag advanced-done

# 推送到远程仓库
git push origin master
git push origin basic-done
git push origin advanced-done
```

## 交付物清单

- [x] 📂 源代码：app.py + requirements.txt
- [x] 📄 项目说明文档：README.md（已更新）
- [ ] 📸 运行截图：需手动生成（推荐 2-3 张）
- [x] 🤖 Agent 交互日志：AI_PROMPTS.md（本文件）

## 待办事项

1. 运行应用并生成截图
2. 执行 git 提交和打标签命令
3. 推送到 GitHub/GitLab 远程仓库
4. 提交截图到仓库
