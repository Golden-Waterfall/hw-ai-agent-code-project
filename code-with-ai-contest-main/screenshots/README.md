# 运行截图说明

## 如何获取截图

### 方法一：手动截图（推荐）

1. 运行应用：
```bash
cd D:/python_programe/code-with-ai-contest-main/code-with-ai-contest-main
venv/Scripts/streamlit run app.py
```

2. 浏览器会自动打开 http://localhost:8501

3. 截取以下场景：
   - **截图1**：完整页面展示，显示热力地图、侧边栏筛选器和统计图表
   - **截图2**：使用侧边栏筛选器筛选特定频段（如 n78），展示联动更新效果
   - **截图3**：地图悬停在某个信号点上，显示详细信息提示框

4. 将截图保存为 PNG/JPG 格式到本目录（screenshots/）

### 方法二：使用自动化工具

如果需要自动化截图，可以使用 Puppeteer 或 Selenium：

```javascript
// 使用 Puppeteer 自动截图示例
const puppeteer = require('puppeteer');

(async () => {
  const browser = await puppeteer.launch();
  const page = await browser.newPage();
  await page.goto('http://localhost:8501');
  await page.screenshot({path: 'screenshots/full_page.png'});
  await browser.close();
})();
```

## 建议截图内容

1. **完整视图截图**：展示整个看板界面，包括地图、图表和统计信息
2. **筛选器交互截图**：展示侧边栏筛选器的使用效果
3. **地图缩放截图**：展示地图的可交互性（如放大后的视图）
4. **数据提示截图**：展示鼠标悬停在数据点上时的信息提示框

## 文件命名建议

- `screenshot_full_view.png` - 完整视图
- `screenshot_filter_effect.png` - 筛选效果
- `screenshot_map_hover.png` - 地图悬停提示
