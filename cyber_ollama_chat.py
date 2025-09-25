import streamlit as st
import ollama
import time
import random

# 页面配置
st.set_page_config(
    page_title="🛸 AI Cyber Space",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 超级科技感CSS样式
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;700&display=swap');
    
    /* 主背景 - 赛博朋克风格 */
    .stApp {
        background: radial-gradient(ellipse at center, #0a0a0a 0%, #1a0033 50%, #000000 100%);
        font-family: 'Rajdhani', sans-serif;
        color: #00ffff;
        overflow-x: hidden;
    }
    
    /* 动态粒子背景 */
    .particles {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        z-index: -1;
    }
    
    .particle {
        position: absolute;
        background: #00ffff;
        border-radius: 50%;
        animation: float 6s infinite ease-in-out;
        box-shadow: 0 0 10px #00ffff, 0 0 20px #00ffff, 0 0 30px #00ffff;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0) rotate(0deg); opacity: 0; }
        50% { transform: translateY(-100vh) rotate(180deg); opacity: 1; }
    }
    
    /* 隐藏默认元素 */
    .stApp > header { background-color: transparent; }
    .stDeployButton { display: none; }
    
    /* 主容器 - 全息效果 */
    .cyber-container {
        background: linear-gradient(135deg, 
            rgba(0, 255, 255, 0.1) 0%,
            rgba(255, 0, 255, 0.1) 50%,
            rgba(0, 255, 0, 0.1) 100%);
        backdrop-filter: blur(15px);
        border: 2px solid transparent;
        background-clip: padding-box;
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem;
        position: relative;
        overflow: hidden;
        box-shadow: 
            0 0 30px rgba(0, 255, 255, 0.3),
            inset 0 0 30px rgba(0, 255, 255, 0.1);
    }
    
    .cyber-container::before {
        content: '';
        position: absolute;
        top: -2px;
        left: -2px;
        right: -2px;
        bottom: -2px;
        background: linear-gradient(45deg, #00ffff, #ff00ff, #ffff00, #00ff00);
        border-radius: 22px;
        z-index: -1;
        animation: borderGlow 3s linear infinite;
    }
    
    @keyframes borderGlow {
        0% { filter: hue-rotate(0deg); }
        100% { filter: hue-rotate(360deg); }
    }
    
    /* 标题 - 超级科技感 */
    .cyber-title {
        text-align: center;
        font-family: 'Orbitron', monospace;
        font-size: 4rem;
        font-weight: 900;
        background: linear-gradient(45deg, #00ffff, #ff00ff, #ffff00);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 1rem;
        text-shadow: 0 0 30px rgba(0, 255, 255, 0.8);
        animation: titlePulse 2s ease-in-out infinite alternate;
        letter-spacing: 0.2em;
    }
    
    @keyframes titlePulse {
        from { 
            transform: scale(1); 
            text-shadow: 0 0 30px rgba(0, 255, 255, 0.8);
        }
        to { 
            transform: scale(1.05); 
            text-shadow: 0 0 50px rgba(0, 255, 255, 1), 0 0 70px rgba(255, 0, 255, 0.8);
        }
    }
    
    /* 副标题 - 矩阵风格 */
    .cyber-subtitle {
        text-align: center;
        font-family: 'Rajdhani', sans-serif;
        font-size: 1.5rem;
        color: #00ff00;
        margin-bottom: 2rem;
        animation: matrixText 4s infinite;
        letter-spacing: 0.1em;
    }
    
    @keyframes matrixText {
        0%, 100% { opacity: 1; color: #00ff00; }
        50% { opacity: 0.7; color: #00ffff; }
    }
    
    /* 全息聊天容器 */
    .hologram-chat {
        background: rgba(0, 0, 0, 0.8);
        border: 1px solid #00ffff;
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        min-height: 500px;
        max-height: 700px;
        overflow-y: auto;
        position: relative;
        box-shadow: 
            inset 0 0 20px rgba(0, 255, 255, 0.2),
            0 0 40px rgba(0, 255, 255, 0.1);
    }
    
    .hologram-chat::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: repeating-linear-gradient(
            0deg,
            transparent,
            transparent 2px,
            rgba(0, 255, 255, 0.03) 2px,
            rgba(0, 255, 255, 0.03) 4px
        );
        pointer-events: none;
    }
    
    /* 聊天区域整体字体设置 */
    .stChatFloatingInputContainer {
        background: rgba(0, 0, 0, 0.9) !important;
        border-radius: 15px !important;
        backdrop-filter: blur(10px) !important;
    }
    
    /* 消息气泡 - 全息效果 + 交互动画 */
    .stChatMessage {
        background: rgba(0, 0, 0, 0.6);
        border: 1px solid rgba(0, 255, 255, 0.5);
        border-radius: 15px;
        margin: 1rem 0;
        padding: 1.5rem;
        position: relative;
        animation: messageAppear 0.8s cubic-bezier(0.25, 0.46, 0.45, 0.94);
        box-shadow: 0 0 20px rgba(0, 255, 255, 0.3);
        transition: all 0.3s ease;
        cursor: pointer;
    }
    
    .stChatMessage:hover {
        transform: scale(1.02);
        box-shadow: 0 0 30px rgba(0, 255, 255, 0.5);
        border-color: #00ffff;
    }
    
    .stChatMessage::before {
        content: '';
        position: absolute;
        top: -2px;
        left: -2px;
        right: -2px;
        bottom: -2px;
        background: linear-gradient(45deg, transparent, #00ffff, transparent);
        border-radius: 17px;
        z-index: -1;
        opacity: 0;
        animation: messageGlow 3s ease-in-out infinite;
    }
    
    @keyframes messageGlow {
        0%, 100% { opacity: 0; }
        50% { opacity: 0.3; }
    }
    
    @keyframes messageAppear {
        0% { 
            opacity: 0; 
            transform: translateY(30px) scale(0.8); 
            filter: blur(10px);
        }
        100% { 
            opacity: 1; 
            transform: translateY(0) scale(1); 
            filter: blur(0);
        }
    }
    
    /* 用户消息 - 蓝色霓虹 */
    .stChatMessage[data-testid*="user"] {
        background: linear-gradient(135deg, rgba(0, 100, 255, 0.3), rgba(0, 255, 255, 0.3));
        border-color: #00ffff;
        margin-left: 15%;
        box-shadow: 0 0 25px rgba(0, 255, 255, 0.6);
    }
    
    .stChatMessage[data-testid*="user"] .stMarkdown {
        color: #ffffff !important;
        font-size: 1.2rem !important;
        font-weight: 600 !important;
        text-shadow: 0 0 10px rgba(0, 255, 255, 0.8) !important;
        font-family: 'Rajdhani', sans-serif !important;
    }
    
    .stChatMessage[data-testid*="user"] p {
        color: #ffffff !important;
        font-size: 1.2rem !important;
        font-weight: 600 !important;
        text-shadow: 0 0 10px rgba(0, 255, 255, 0.8) !important;
        margin: 0 !important;
    }
    
    /* AI消息 - 紫色霓虹 */
    .stChatMessage[data-testid*="assistant"] {
        background: linear-gradient(135deg, rgba(255, 0, 255, 0.3), rgba(128, 0, 255, 0.3));
        border-color: #ff00ff;
        margin-right: 15%;
        box-shadow: 0 0 25px rgba(255, 0, 255, 0.6);
    }
    
    .stChatMessage[data-testid*="assistant"] .stMarkdown {
        color: #e0e0e0 !important;
        font-size: 1.1rem !important;
        font-weight: 400 !important;
        line-height: 1.6 !important;
        text-shadow: 0 0 8px rgba(255, 0, 255, 0.6) !important;
        font-family: 'Rajdhani', sans-serif !important;
    }
    
    .stChatMessage[data-testid*="assistant"] p {
        color: #e0e0e0 !important;
        font-size: 1.1rem !important;
        font-weight: 400 !important;
        line-height: 1.6 !important;
        text-shadow: 0 0 8px rgba(255, 0, 255, 0.6) !important;
        margin-bottom: 0.8rem !important;
    }
    
    /* 用户头像区域 */
    .stChatMessage[data-testid*="user"] .stChatMessageAvatarUser {
        background: linear-gradient(45deg, #00ffff, #0080ff) !important;
        color: #000000 !important;
        font-size: 1.5rem !important;
        text-shadow: none !important;
    }
    
    /* AI头像区域 */
    .stChatMessage[data-testid*="assistant"] .stChatMessageAvatarAssistant {
        background: linear-gradient(45deg, #ff00ff, #8000ff) !important;
        color: #ffffff !important;
        font-size: 1.5rem !important;
        text-shadow: 0 0 10px rgba(255, 0, 255, 0.8) !important;
    }
    
    /* 输入框 - 赛博风格 */
    .stChatInput > div > div > input {
        background: rgba(0, 0, 0, 0.8) !important;
        border: 2px solid #00ffff !important;
        border-radius: 25px !important;
        color: #00ffff !important;
        font-family: 'Rajdhani', sans-serif !important;
        font-size: 1.1rem !important;
        padding: 1rem 1.5rem !important;
        box-shadow: 
            inset 0 0 10px rgba(0, 255, 255, 0.2),
            0 0 20px rgba(0, 255, 255, 0.3) !important;
    }
    
    .stChatInput > div > div > input:focus {
        border-color: #ff00ff !important;
        box-shadow: 
            inset 0 0 15px rgba(255, 0, 255, 0.3),
            0 0 30px rgba(255, 0, 255, 0.5) !important;
        animation: inputGlow 1s ease-in-out infinite alternate;
    }
    
    @keyframes inputGlow {
        from { box-shadow: inset 0 0 15px rgba(255, 0, 255, 0.3), 0 0 30px rgba(255, 0, 255, 0.5); }
        to { box-shadow: inset 0 0 25px rgba(255, 0, 255, 0.5), 0 0 50px rgba(255, 0, 255, 0.8); }
    }
    
    /* 按钮 - 全息按钮 */
    .stButton > button {
        background: linear-gradient(45deg, rgba(0, 255, 255, 0.2), rgba(255, 0, 255, 0.2)) !important;
        color: #00ffff !important;
        border: 2px solid #00ffff !important;
        border-radius: 25px !important;
        padding: 0.8rem 2rem !important;
        font-family: 'Orbitron', monospace !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.1em !important;
        transition: all 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94) !important;
        box-shadow: 0 0 20px rgba(0, 255, 255, 0.4) !important;
    }
    
    .stButton > button:hover {
        background: linear-gradient(45deg, rgba(255, 0, 255, 0.3), rgba(0, 255, 255, 0.3)) !important;
        border-color: #ff00ff !important;
        transform: translateY(-3px) scale(1.05) !important;
        box-shadow: 0 10px 30px rgba(255, 0, 255, 0.6) !important;
        color: #ff00ff !important;
    }
    
    /* 侧边栏 - 控制面板风格 */
    .css-1d391kg {
        background: linear-gradient(180deg, rgba(0, 0, 0, 0.9), rgba(0, 20, 40, 0.9)) !important;
        border-right: 2px solid #00ffff !important;
    }
    
    /* 统计卡片 - 数据面板 */
    .data-panel {
        background: rgba(0, 0, 0, 0.8);
        border: 1px solid #00ff00;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 0.5rem 0;
        text-align: center;
        position: relative;
        overflow: hidden;
        transition: all 0.3s ease;
        box-shadow: 0 0 15px rgba(0, 255, 0, 0.3);
    }
    
    .data-panel::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(0, 255, 0, 0.2), transparent);
        transition: left 0.5s;
    }
    
    .data-panel:hover::before {
        left: 100%;
    }
    
    .data-panel:hover {
        transform: scale(1.05);
        box-shadow: 0 0 25px rgba(0, 255, 0, 0.5);
        border-color: #00ffff;
    }
    
    .stat-number {
        font-family: 'Orbitron', monospace;
        font-size: 2.5rem;
        font-weight: 900;
        color: #00ff00;
        text-shadow: 0 0 10px #00ff00;
        animation: numberGlow 2s ease-in-out infinite alternate;
    }
    
    @keyframes numberGlow {
        from { text-shadow: 0 0 10px #00ff00; }
        to { text-shadow: 0 0 20px #00ff00, 0 0 30px #00ff00; }
    }
    
    .stat-label {
        font-family: 'Rajdhani', sans-serif;
        color: #00ffff;
        font-size: 1rem;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-top: 0.5rem;
    }
    
    /* 加载动画 - 量子效果 */
    .quantum-loader {
        display: inline-block;
        width: 40px;
        height: 40px;
        border: 3px solid rgba(0, 255, 255, 0.3);
        border-radius: 50%;
        border-top-color: #00ffff;
        border-right-color: #ff00ff;
        animation: quantumSpin 1s cubic-bezier(0.68, -0.55, 0.265, 1.55) infinite;
        box-shadow: 0 0 20px rgba(0, 255, 255, 0.5);
    }
    
    @keyframes quantumSpin {
        0% { 
            transform: rotate(0deg) scale(1);
            border-top-color: #00ffff;
            border-right-color: #ff00ff;
        }
        50% { 
            transform: rotate(180deg) scale(1.2);
            border-top-color: #ff00ff;
            border-right-color: #00ff00;
        }
        100% { 
            transform: rotate(360deg) scale(1);
            border-top-color: #00ffff;
            border-right-color: #ff00ff;
        }
    }
    
    /* 状态指示器 */
    .status-indicator {
        display: inline-block;
        width: 12px;
        height: 12px;
        background: #00ff00;
        border-radius: 50%;
        margin-right: 0.5rem;
        animation: statusPulse 2s ease-in-out infinite;
        box-shadow: 0 0 10px #00ff00;
    }
    
    @keyframes statusPulse {
        0%, 100% { 
            opacity: 1; 
            transform: scale(1);
            box-shadow: 0 0 10px #00ff00;
        }
        50% { 
            opacity: 0.6; 
            transform: scale(1.2);
            box-shadow: 0 0 20px #00ff00;
        }
    }
    
    /* 扫描线效果 - 多重扫描 */
    .scan-line {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 2px;
        background: linear-gradient(90deg, transparent, #00ffff, transparent);
        animation: scanMove 3s linear infinite;
        z-index: 1000;
        pointer-events: none;
    }
    
    .scan-line-2 {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 1px;
        background: linear-gradient(90deg, transparent, #ff00ff, transparent);
        animation: scanMove 4s linear infinite reverse;
        z-index: 1000;
        pointer-events: none;
        animation-delay: 1.5s;
    }
    
    .scan-line-3 {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 1px;
        background: linear-gradient(90deg, transparent, #00ff00, transparent);
        animation: scanMove 5s linear infinite;
        z-index: 1000;
        pointer-events: none;
        animation-delay: 3s;
    }
    
    @keyframes scanMove {
        0% { transform: translateY(0vh); opacity: 1; }
        100% { transform: translateY(100vh); opacity: 0; }
    }
    
    /* 全屏网格效果 */
    .cyber-grid {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            linear-gradient(rgba(0, 255, 255, 0.1) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 255, 255, 0.1) 1px, transparent 1px);
        background-size: 50px 50px;
        pointer-events: none;
        z-index: -2;
        animation: gridPulse 4s ease-in-out infinite alternate;
    }
    
    @keyframes gridPulse {
        0% { opacity: 0.3; }
        100% { opacity: 0.1; }
    }
    
    /* 浮动全息图标 */
    .floating-icon {
        position: fixed;
        font-size: 2rem;
        color: rgba(0, 255, 255, 0.6);
        animation: floatingIcon 6s ease-in-out infinite;
        pointer-events: none;
        z-index: 500;
    }
    
    @keyframes floatingIcon {
        0%, 100% { 
            transform: translateY(0) rotate(0deg); 
            opacity: 0.6;
        }
        50% { 
            transform: translateY(-20px) rotate(180deg); 
            opacity: 1;
        }
    }
    
    /* 数据流动画 */
    .data-stream {
        position: fixed;
        right: 0;
        top: 0;
        width: 2px;
        height: 100%;
        background: linear-gradient(to bottom, 
            transparent, 
            #00ffff, 
            transparent);
        animation: dataFlow 2s linear infinite;
        pointer-events: none;
        z-index: 600;
    }
    
    @keyframes dataFlow {
        0% { transform: translateY(-100%); }
        100% { transform: translateY(100%); }
    }
    
    /* 文字输入效果 */
    .typing-effect::after {
        content: '▊';
        animation: blink 1s infinite;
        color: #00ffff;
    }
    
    @keyframes blink {
        0%, 50% { opacity: 1; }
        51%, 100% { opacity: 0; }
    }
    
    /* 选择框美化 */
    .stSelectbox > div > div {
        background: rgba(0, 0, 0, 0.8) !important;
        border: 2px solid #00ffff !important;
        border-radius: 10px !important;
        color: #00ffff !important;
    }
    
    /* 滚动条美化 */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(0, 0, 0, 0.5);
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #00ffff, #ff00ff);
        border-radius: 10px;
        box-shadow: 0 0 10px rgba(0, 255, 255, 0.5);
    }
    
    ::-webkit-scrollbar-thumb:hover {
        box-shadow: 0 0 20px rgba(0, 255, 255, 0.8);
    }
    
    /* 交互式按钮特效 */
    .interactive-btn {
        background: linear-gradient(45deg, rgba(0, 255, 255, 0.2), rgba(255, 0, 255, 0.2));
        border: 2px solid #00ffff;
        border-radius: 25px;
        color: #00ffff;
        padding: 0.8rem 2rem;
        font-family: 'Orbitron', monospace;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        cursor: pointer;
        position: relative;
        overflow: hidden;
        transition: all 0.3s ease;
    }
    
    .interactive-btn::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
        transition: left 0.5s;
    }
    
    .interactive-btn:hover::before {
        left: 100%;
    }
    
    .interactive-btn:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 25px rgba(0, 255, 255, 0.5);
        border-color: #ff00ff;
        color: #ff00ff;
    }
    
    .interactive-btn:active {
        transform: translateY(0);
        box-shadow: 0 5px 15px rgba(0, 255, 255, 0.3);
    }
    
    /* 波纹效果 */
    .ripple {
        position: relative;
        overflow: hidden;
    }
    
    .ripple::after {
        content: '';
        position: absolute;
        top: 50%;
        left: 50%;
        width: 0;
        height: 0;
        border-radius: 50%;
        background: rgba(0, 255, 255, 0.5);
        transform: translate(-50%, -50%);
        transition: width 0.6s, height 0.6s;
    }
    
    .ripple:active::after {
        width: 300px;
        height: 300px;
    }
    
    /* 3D 翻转卡片效果 */
    .flip-card {
        background-color: transparent;
        width: 100%;
        height: 200px;
        perspective: 1000px;
        margin: 1rem 0;
    }
    
    .flip-card-inner {
        position: relative;
        width: 100%;
        height: 100%;
        text-align: center;
        transition: transform 0.6s;
        transform-style: preserve-3d;
        cursor: pointer;
    }
    
    .flip-card:hover .flip-card-inner {
        transform: rotateY(180deg);
    }
    
    .flip-card-front, .flip-card-back {
        position: absolute;
        width: 100%;
        height: 100%;
        -webkit-backface-visibility: hidden;
        backface-visibility: hidden;
        border-radius: 15px;
        border: 2px solid #00ffff;
        background: rgba(0, 0, 0, 0.8);
        display: flex;
        align-items: center;
        justify-content: center;
        flex-direction: column;
    }
    
    .flip-card-back {
        transform: rotateY(180deg);
        border-color: #ff00ff;
    }
    
    /* 脉冲动画元素 */
    .pulse-element {
        animation: pulse 2s ease-in-out infinite;
    }
    
    @keyframes pulse {
        0% {
            box-shadow: 0 0 0 0 rgba(0, 255, 255, 0.7);
        }
        70% {
            box-shadow: 0 0 0 10px rgba(0, 255, 255, 0);
        }
        100% {
            box-shadow: 0 0 0 0 rgba(0, 255, 255, 0);
        }
    }
    
    /* 全息投影效果 */
    .hologram-text {
        color: #00ffff;
        text-shadow: 
            0 0 5px #00ffff,
            0 0 10px #00ffff,
            0 0 15px #00ffff,
            0 0 20px #00ffff;
        animation: hologramFlicker 0.15s infinite linear alternate-reverse;
    }
    
    @keyframes hologramFlicker {
        0% { opacity: 1; }
        100% { opacity: 0.98; }
    }
    
    /* 强制文字可见性 */
    .stChatMessage * {
        color: inherit !important;
    }
    
    /* 用户消息文字标识 */
    .stChatMessage[data-testid*="user"]::after {
        content: "💬 QUESTION";
        position: absolute;
        top: -10px;
        right: 10px;
        font-size: 0.8rem;
        color: #00ffff;
        background: rgba(0, 0, 0, 0.8);
        padding: 0.2rem 0.5rem;
        border-radius: 5px;
        font-family: 'Orbitron', monospace;
        font-weight: 700;
        text-shadow: 0 0 10px #00ffff;
    }
    
    /* AI消息文字标识 */
    .stChatMessage[data-testid*="assistant"]::after {
        content: "🤖 ANSWER";
        position: absolute;
        top: -10px;
        right: 10px;
        font-size: 0.8rem;
        color: #ff00ff;
        background: rgba(0, 0, 0, 0.8);
        padding: 0.2rem 0.5rem;
        border-radius: 5px;
        font-family: 'Orbitron', monospace;
        font-weight: 700;
        text-shadow: 0 0 10px #ff00ff;
    }
    
    /* 确保代码块可见 */
    .stChatMessage pre {
        background: rgba(0, 0, 0, 0.8) !important;
        border: 1px solid #00ffff !important;
        color: #00ff00 !important;
        font-family: 'Courier New', monospace !important;
    }
    
    /* 确保链接可见 */
    .stChatMessage a {
        color: #ffff00 !important;
        text-decoration: underline !important;
        text-shadow: 0 0 5px #ffff00 !important;
    }
</style>
""", unsafe_allow_html=True)

# 增强的视觉效果和动画
st.markdown("""
<div class="cyber-grid"></div>
<div class="particles" id="particles"></div>
<div class="scan-line"></div>
<div class="scan-line-2"></div>
<div class="scan-line-3"></div>
<div class="data-stream"></div>
<div class="floating-icons" id="floating-icons"></div>

<script>
// 创建粒子系统
function createParticles() {
    const particles = document.getElementById('particles');
    if (!particles) return;
    
    for (let i = 0; i < 80; i++) {
        const particle = document.createElement('div');
        particle.className = 'particle';
        particle.style.left = Math.random() * 100 + '%';
        particle.style.width = particle.style.height = Math.random() * 6 + 2 + 'px';
        particle.style.animationDelay = Math.random() * 6 + 's';
        particle.style.animationDuration = (Math.random() * 4 + 3) + 's';
        
        // 随机颜色
        const colors = ['#00ffff', '#ff00ff', '#00ff00', '#ffff00'];
        particle.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];
        particle.style.boxShadow = `0 0 10px ${particle.style.backgroundColor}`;
        
        particles.appendChild(particle);
    }
}

// 创建浮动图标
function createFloatingIcons() {
    const container = document.getElementById('floating-icons');
    if (!container) return;
    
    const icons = ['🛸', '⚡', '🌌', '🔮', '💎', '⭐', '🚀', '🌟'];
    
    for (let i = 0; i < 12; i++) {
        const icon = document.createElement('div');
        icon.className = 'floating-icon';
        icon.innerHTML = icons[Math.floor(Math.random() * icons.length)];
        icon.style.left = Math.random() * 95 + '%';
        icon.style.top = Math.random() * 90 + '%';
        icon.style.animationDelay = Math.random() * 6 + 's';
        icon.style.animationDuration = (Math.random() * 4 + 4) + 's';
        container.appendChild(icon);
    }
}

// 添加点击波纹效果
function addRippleEffect() {
    document.addEventListener('click', function(e) {
        const ripple = document.createElement('div');
        ripple.style.position = 'fixed';
        ripple.style.left = e.clientX + 'px';
        ripple.style.top = e.clientY + 'px';
        ripple.style.width = '0';
        ripple.style.height = '0';
        ripple.style.background = 'rgba(0, 255, 255, 0.6)';
        ripple.style.borderRadius = '50%';
        ripple.style.pointerEvents = 'none';
        ripple.style.zIndex = '9999';
        ripple.style.animation = 'rippleExpand 0.6s ease-out forwards';
        document.body.appendChild(ripple);
        
        setTimeout(() => ripple.remove(), 600);
    });
}

// 动态背景效果
function createDynamicBackground() {
    let hue = 0;
    setInterval(() => {
        hue += 0.5;
        document.body.style.filter = `hue-rotate(${hue % 360}deg)`;
    }, 100);
}

// 初始化所有效果
createParticles();
createFloatingIcons();
addRippleEffect();

// 添加键盘快捷键
document.addEventListener('keydown', function(e) {
    if (e.ctrlKey && e.key === 'Enter') {
        // 触发发送消息
        const chatInput = document.querySelector('input[placeholder*="Enter your command"]');
        if (chatInput) {
            chatInput.focus();
        }
    }
    
    if (e.key === 'Escape') {
        // 清除聊天
        const clearBtn = document.querySelector('button:contains("Reset Neural Network")');
        if (clearBtn) {
            clearBtn.click();
        }
    }
});
</script>

<style>
@keyframes rippleExpand {
    0% {
        width: 0;
        height: 0;
        opacity: 1;
        margin: -1px;
    }
    100% {
        width: 100px;
        height: 100px;
        opacity: 0;
        margin: -50px;
    }
}
</style>
""", unsafe_allow_html=True)

# 主标题区域
st.markdown('''
<div class="cyber-title">🛸 AI CYBER SPACE 🌌</div>
<div class="cyber-subtitle">⚡ Neural Network Interface | Quantum Computing Powered | Future is Now ⚡</div>
''', unsafe_allow_html=True)

# 侧边栏 - 控制面板
with st.sidebar:
    st.markdown("### 🖥️ System Control Panel")
    
    if "messages" not in st.session_state:
        st.session_state["messages"] = []
    
    # 系统状态
    st.markdown('''
    <div style="color: #00ff00; font-family: 'Orbitron', monospace; margin-bottom: 1rem;">
        <div><span class="status-indicator"></span>Quantum CPU: Online</div>
        <div><span class="status-indicator"></span>Neural Net: Active</div>
        <div><span class="status-indicator"></span>Data Flow: Stable</div>
    </div>
    ''', unsafe_allow_html=True)
    
    # 统计面板
    total_messages = len(st.session_state["messages"])
    user_messages = len([msg for msg in st.session_state["messages"] if msg["role"] == "user"])
    ai_messages = len([msg for msg in st.session_state["messages"] if msg["role"] == "assistant"])
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f'''
        <div class="data-panel">
            <div class="stat-number">{total_messages:03d}</div>
            <div class="stat-label">Data Packets</div>
        </div>
        ''', unsafe_allow_html=True)
    
    with col2:
        st.markdown(f'''
        <div class="data-panel">
            <div class="stat-number">{user_messages:03d}</div>
            <div class="stat-label">User Commands</div>
        </div>
        ''', unsafe_allow_html=True)
    
    st.markdown("### ⚙️ System Configuration")
    
    # AI模型选择
    model_options = ["llama3.2:latest", "llama3.2:1b"]
    selected_model = st.selectbox("🤖 AI Core Module", model_options, index=0)
    
    # 响应模式
    response_mode = st.selectbox("🧠 Response Mode", ["Standard Mode", "Creative Mode", "Precision Mode"], index=0)
    
    # 交互式按钮区域
    col_btn1, col_btn2 = st.columns(2)
    
    with col_btn1:
        # 系统重置
        if st.button("🔄 Reset Neural Network", key="reset_btn"):
            st.session_state["messages"] = []
            st.balloons()  # 添加视觉反馈
            st.rerun()
    
    with col_btn2:
        # 系统诊断
        if st.button("🔍 System Diagnostics", key="diag_btn"):
            st.success("✅ All systems operating normally")
            st.info("🧠 AI Module: 100% Active")
            st.info("⚡ Quantum Processor: Optimal Performance")
            st.snow()  # 添加特效
    
    # 新增交互功能
    st.markdown("### 🎮 Interactive Controls")
    
    # 3D翻转卡片
    st.markdown("""
    <div class="flip-card">
        <div class="flip-card-inner">
            <div class="flip-card-front">
                <h3 class="hologram-text">🔮 NEURAL STATUS</h3>
                <p style="color: #00ff00;">ACTIVE</p>
            </div>
            <div class="flip-card-back">
                <h3 class="hologram-text">⚡ POWER LEVEL</h3>
                <p style="color: #ff00ff;">9000+</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # 脉冲按钮
    if st.button("🚀 Boost Performance", key="boost_btn"):
        st.markdown('<div class="pulse-element" style="background: #00ffff; height: 20px; border-radius: 10px;"></div>', unsafe_allow_html=True)
        st.success("🔥 Performance Boosted!")
    
    # 主题切换
    theme = st.selectbox("🎨 Visual Theme", ["Cyberpunk", "Matrix", "Neon City", "Deep Space"], index=0)
    
    # 音效控制
    sound_enabled = st.checkbox("🔊 Sound Effects", value=False)
    
    # 动画速度
    animation_speed = st.slider("⚡ Animation Speed", min_value=0.5, max_value=2.0, value=1.0, step=0.1)

# 主界面容器
with st.container():
    st.markdown('<div class="cyber-container">', unsafe_allow_html=True)
    
    # 显示聊天历史
    for i, msg in enumerate(st.session_state.messages):
        avatar = "👤" if msg["role"] == "user" else "🤖"
        with st.chat_message(msg["role"], avatar=avatar):
            st.write(msg["content"])
    
    # 用户输入处理
    if prompt := st.chat_input("🌌 Enter your command...", key="cyber_input"):
        # 显示用户消息
        with st.chat_message("user", avatar="👤"):
            st.write(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # AI处理和响应
        with st.chat_message("assistant", avatar="🤖"):
            with st.spinner('🔮 Quantum Brain Processing...'):
                try:
                    # 消息占位符
                    message_placeholder = st.empty()
                    
                    # 根据响应模式调整提示
                    system_prompt = ""
                    if response_mode == "Creative Mode":
                        system_prompt = "Please respond with creativity and imagination."
                    elif response_mode == "Precision Mode":
                        system_prompt = "Please provide precise and detailed answers."
                    
                    full_prompt = f"{system_prompt} {prompt}" if system_prompt else prompt
                    
                    # 调用AI模型
                    response = ollama.chat(
                        model=selected_model,
                        messages=[{"role": "user", "content": full_prompt}]
                    )
                    
                    ai_response = response['message']['content']
                    
                    # 科幻打字机效果
                    displayed_text = ""
                    for i, char in enumerate(ai_response):
                        displayed_text += char
                        # 添加打字效果类
                        message_placeholder.markdown(f'<div class="typing-effect">{displayed_text}</div>', unsafe_allow_html=True)
                        time.sleep(0.02)  # 调整打字速度
                    
                    # 最终显示完整消息
                    message_placeholder.write(ai_response)
                    st.session_state.messages.append({"role": "assistant", "content": ai_response})
                    
                except Exception as e:
                    error_msg = f"🚨 System Error: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})
    
    st.markdown('</div>', unsafe_allow_html=True)

# 增强的底部状态栏
st.markdown("---")

# 实时状态指示器
st.markdown("""
<div style="display: flex; justify-content: space-between; align-items: center; padding: 1rem; background: rgba(0, 0, 0, 0.5); border-radius: 10px; border: 1px solid #00ffff;">
    <div style="display: flex; align-items: center;">
        <span class="status-indicator pulse-element"></span>
        <span class="hologram-text">Quantum Status: Synchronized</span>
    </div>
    <div style="color: #00ffff;">🤖 AI Core: """ + selected_model + """</div>
    <div style="color: #ff00ff;">🧠 Mode: """ + response_mode + """</div>
    <div style="color: #00ff00;">⚡ Latency: < 0.1ms</div>
</div>
""", unsafe_allow_html=True)

# 交互式进度条
progress_col1, progress_col2, progress_col3 = st.columns(3)

with progress_col1:
    st.markdown("**🔋 System Power**")
    power_progress = st.progress(0.95)
    st.markdown('<small style="color: #00ff00;">95% Optimal</small>', unsafe_allow_html=True)

with progress_col2:
    st.markdown("**🧠 Neural Activity**")
    neural_progress = st.progress(0.88)
    st.markdown('<small style="color: #00ffff;">88% Active</small>', unsafe_allow_html=True)

with progress_col3:
    st.markdown("**🌐 Network Sync**")
    network_progress = st.progress(0.92)
    st.markdown('<small style="color: #ff00ff;">92% Synced</small>', unsafe_allow_html=True)

# 高级交互效果和实时动画
st.markdown("""
<script>
// 动态效果脚本
document.addEventListener('DOMContentLoaded', function() {
    // 随机闪烁效果
    setInterval(() => {
        const elements = document.querySelectorAll('.status-indicator');
        elements.forEach(el => {
            if (Math.random() > 0.8) {
                el.style.animation = 'statusPulse 0.3s ease-in-out';
                setTimeout(() => {
                    el.style.animation = 'statusPulse 2s ease-in-out infinite';
                }, 300);
            }
        });
    }, 2000);
    
    // 增强的鼠标跟踪光效
    document.addEventListener('mousemove', (e) => {
        // 主光圈
        const cursor = document.createElement('div');
        cursor.style.position = 'fixed';
        cursor.style.left = e.clientX + 'px';
        cursor.style.top = e.clientY + 'px';
        cursor.style.width = '15px';
        cursor.style.height = '15px';
        cursor.style.background = 'rgba(0, 255, 255, 0.4)';
        cursor.style.borderRadius = '50%';
        cursor.style.pointerEvents = 'none';
        cursor.style.zIndex = '9999';
        cursor.style.animation = 'fade 1s ease-out forwards';
        cursor.style.boxShadow = '0 0 20px rgba(0, 255, 255, 0.6)';
        document.body.appendChild(cursor);
        
        // 次级光圈
        setTimeout(() => {
            const cursor2 = document.createElement('div');
            cursor2.style.position = 'fixed';
            cursor2.style.left = e.clientX + 'px';
            cursor2.style.top = e.clientY + 'px';
            cursor2.style.width = '8px';
            cursor2.style.height = '8px';
            cursor2.style.background = 'rgba(255, 0, 255, 0.6)';
            cursor2.style.borderRadius = '50%';
            cursor2.style.pointerEvents = 'none';
            cursor2.style.zIndex = '10000';
            cursor2.style.animation = 'fade 1.5s ease-out forwards';
            document.body.appendChild(cursor2);
            setTimeout(() => cursor2.remove(), 1500);
        }, 100);
        
        setTimeout(() => cursor.remove(), 1000);
    });
    
    // 键盘特效
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
            // 发送特效
            const flash = document.createElement('div');
            flash.style.position = 'fixed';
            flash.style.top = '0';
            flash.style.left = '0';
            flash.style.width = '100%';
            flash.style.height = '100%';
            flash.style.background = 'rgba(0, 255, 255, 0.1)';
            flash.style.pointerEvents = 'none';
            flash.style.zIndex = '9998';
            flash.style.animation = 'flashEffect 0.3s ease-out forwards';
            document.body.appendChild(flash);
            setTimeout(() => flash.remove(), 300);
        }
    });
    
    // 实时系统监控动画
    setInterval(() => {
        const progressBars = document.querySelectorAll('.stProgress > div > div');
        progressBars.forEach(bar => {
            const currentWidth = parseFloat(bar.style.width) || 85;
            const variation = (Math.random() - 0.5) * 5;
            const newWidth = Math.max(80, Math.min(98, currentWidth + variation));
            bar.style.width = newWidth + '%';
            bar.style.transition = 'width 0.5s ease';
        });
    }, 3000);
});

// 新增动画样式
const advancedStyles = document.createElement('style');
advancedStyles.textContent = 
    '@keyframes fade { 0% { opacity: 0.8; transform: scale(1); } 100% { opacity: 0; transform: scale(3); } }' +
    '@keyframes flashEffect { 0% { opacity: 0; } 50% { opacity: 1; } 100% { opacity: 0; } }' +
    '.interactive-element { transition: all 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94); }' +
    '.interactive-element:hover { transform: scale(1.05) rotateZ(1deg); filter: drop-shadow(0 0 10px rgba(0, 255, 255, 0.5)); }';
document.head.appendChild(advancedStyles);
</script>
""", unsafe_allow_html=True)
