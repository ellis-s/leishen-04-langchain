# Agent App

## 这个项目是如何创建的

```bash
npx create-agent-chat-app --project-name my-chat-ui
```

这个项目目前只是体验了下前端 web 模块，agent 服务使用的是 Python langchain 开发的。

## 学习时使用步骤

### 1. 安装依赖

> 如果遇到问题，可以尝试使用 --force 参数。

```bash
npm install

# npm install --force
```

### 2. 启动项目

```bash
npm run web
```

### 3. 启动 agent 服务

在项目根目录下执行：

```bash
langgraph dev
```

### 4. 访问项目

在浏览器中访问 <http://localhost:3000> 即可。然后把 agent 服务地址（<http://localhost:2024）和> agent id 填写到页面上点击开始即可。
