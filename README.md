# 🪄 Image Background Remover

一个简洁的图片背景消除工具。

## 功能

- 拖拽或上传图片
- 自动移除背景
- 下载透明背景 PNG

## 技术栈

- **后端**: Python + Flask + rembg (u2net 模型)
- **前端**: 原生 HTML/CSS/JS，无框架依赖

## 本地运行

```bash
# 安装依赖
pip install -r requirements.txt

# 启动服务
python app.py
```

访问 http://localhost:5000

## 生产环境部署

```bash
# 使用 gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# 或用 nginx 反代 5000 端口
```

## API

| 端点 | 方法 | 说明 |
|------|------|------|
| `/remove-bg` | POST | 上传图片，返回去背景后的 base64 PNG |
| `/health` | GET | 健康检查 |

## 项目结构

```
image-background-remover/
├── app.py          # Flask 后端
├── index.html      # 前端页面
├── requirements.txt
└── README.md
```
