# GuardianTrade - Your AI Risk Manager for Crypto

![tag:innovationlab](https://img.shields.io/badge/innovationlab-3D8BD3)
![tag:hackathon](https://img.shields.io/badge/hackathon-5F43F1)

**It watches your wallet, analyzes your positions, and steps in before a bad trade turns into a disaster.**

GuardianTrade is an innovative AI-powered crypto risk management and protection platform that continuously monitors your portfolio for threats and automatically protects your capital. The platform combines real-time risk analysis, AI-powered threat detection, and automated protective exits through an intelligent multi-agent system.

## 🎯 Project Overview

GuardianTrade revolutionizes crypto portfolio protection by introducing a multi-agent system that continuously monitors your own holdings for risks rather than copying others. Users connect their wallet address, and our AI agents provide real-time risk analysis, threat detection, and automated protective exits when critical thresholds are exceeded.

## 🤖 Agent Information

### GuardianTrade Risk Agent
- **Name:** `guardian_risk_agent`
- **Seed:** `guardian_risk_agent_seed1091091`
- **Port:** `8100`
- **Function:** Main risk monitoring and portfolio protection agent
- **Endpoints:**
  - `GET /health` - Health check
  - `POST /chat` - Chat interface for commands
  - `GET /agent_messages` - Retrieve agent messages
- **Features:** Real-time portfolio scanning, risk scoring, automated protection

### GuardianTrade MeTTa Agent  
- **Name:** `guardian_metta_agent`
- **Seed:** `guardian_metta_agent_seed_2025`
- **Port:** `8101`
- **Function:** Advanced reasoning and decision-making using MeTTa framework
- **Capabilities:** Complex risk analysis, pattern recognition, automated decision trees
- **Features:** Symbolic AI reasoning, knowledge graph processing, intelligent decision making

> **Note:** Agent addresses are generated deterministically from their seeds when the agents start up. Run the agents to see their full addresses in the startup logs.

### 🛡️ Key Features

- **Real-time Portfolio Risk Monitoring**: Continuous scanning of your positions for emerging threats
- **Multi-Agent Threat Detection**: Specialized AI agents for rug pulls, volatility protection, and risk analysis
- **Automated Protective Exits**: Smart contract-powered emergency exits to safety when critical risks detected
- **Comprehensive Risk Scoring**: 0-100 risk assessment with actionable insights
- **Smart Contract Vulnerability Scanning**: Honeypot detection and contract safety analysis
- **Whale Movement Tracking**: Monitor large holder activity that could impact your positions
- **Cross-Chain Protection**: Seamless monitoring across multiple blockchain networks

## 🏗️ Architecture

The platform consists of three specialized AI agents working in coordination:

1. **Risk Monitoring Agent**: Real-time portfolio scanning and overall risk assessment
2. **Rug Pull Detection Agent**: Smart contract analysis, liquidity monitoring, and scam detection
3. **Volatility Protection Agent**: Market volatility analysis, correlation tracking, and flash crash protection

All agents are registered on ASI's Agentverse and communicate through the ASI One chat protocol, making them accessible and integratable with other AI agents in the ecosystem.

## 🛠️ Tech Stack

### Frontend
- **React/Next.js**: Modern risk dashboard with real-time updates
- **Risk Visualization**: Interactive charts and risk scoring displays
- **Real-time Monitoring**: Live portfolio risk status and alerts

### Backend
- **Python**: Core agent logic and risk analysis algorithms
- **Multi-Agent System**: Specialized agents for different risk categories
- **Real-time Processing**: Continuous monitoring and alert systems

### APIs & Services
- **1inch Portfolio API**: Wallet balance and transaction history analysis
- **1inch Swap API**: Emergency exit execution and price discovery
- **Polygon x402**: Automated protective exit processing
- **ASI Agentverse**: Agent coordination and communication

### Blockchain Integration
- **Multi-chain Support**: Protection across all major EVM chains
- **Smart Contract Analysis**: Automated vulnerability and honeypot detection
- **Automated Exit Execution**: Emergency swaps to safety when risks detected

## 📋 Dependencies & Resources

### Required Software
- **Python 3.8+** - [Download Python](https://python.org/downloads/)
- **Node.js 16+** - [Download Node.js](https://nodejs.org/)
- **npm or yarn** - Package manager for frontend

### Python Dependencies
- **uAgents 0.22.9** - [uAgents Framework](https://github.com/fetchai/uAgents)
- **web3.py 7.13.0** - [Web3 Python](https://web3py.readthedocs.io/)
- **httpx 0.27.0** - [HTTPX Client](https://www.python-httpx.org/)
- **python-dotenv 1.0.1** - [Python Dotenv](https://github.com/theskumar/python-dotenv)
- **hyperon** - [MeTTa Framework](https://github.com/trueagi-io/hyperon-experimental)

### Frontend Dependencies
- **Next.js 15.5.4** - [Next.js Framework](https://nextjs.org/)
- **React 19.1.0** - [React Library](https://react.dev/)
- **Wagmi 2.17.5** - [Wagmi Ethereum Library](https://wagmi.sh/)
- **TailwindCSS 4** - [TailwindCSS](https://tailwindcss.com/)

### External APIs & Services

#### Required APIs
- **ASI One API** - [Get API Key](https://api.asi1.ai/) - For AI-powered risk analysis
- **1inch Portfolio API** - [Get API Key](https://portal.1inch.dev/) - Portfolio data and emergency exits
- **1inch Swap API** - [Documentation](https://docs.1inch.io/docs/aggregation-protocol/api/swagger) - Automated protective swaps

#### Optional APIs (Enhanced Features)
- **Polygon x402** - [Polygon Documentation](https://polygon.technology/) - Automated transaction execution
- **PolygonScan API** - [Get API Key](https://polygonscan.com/apis) - Blockchain data analysis
- **DefiLlama API** - [Documentation](https://defillama.com/docs/api) - DeFi protocol data
- **Whale Alert API** - [Get API Key](https://whale-alert.io/) - Large transaction monitoring

### Blockchain RPC Endpoints
The project supports multiple chains. Default free RPC endpoints are provided, but for production use, consider:
- **Ethereum**: [Alchemy](https://alchemy.com/), [Infura](https://infura.io/)
- **Polygon**: [QuickNode](https://quicknode.com/), [Ankr](https://ankr.com/)
- **Arbitrum**: [Arbitrum RPC](https://arbitrum.io/), [Chainlist](https://chainlist.org/)
- **Base**: [Base Network](https://base.org/), [Public RPC](https://docs.base.org/)

## 🚀 Getting Started

Follow these steps to get GuardianTrade protection running for your portfolio.

### 1. Set Up the Environment

First, create and activate a Python virtual environment:

```bash
# Create the virtual environment
python3 -m venv .venv

# Activate the virtual environment (Linux/Mac)
source .venv/bin/activate

# Activate the virtual environment (Windows)
.venv\Scripts\activate
```

### 2. Install Backend Dependencies

Install all necessary Python packages:

```bash
cd agents
pip install -r requirements.txt
```

### 3. Install Frontend Dependencies

Set up the Next.js frontend:

```bash
cd frontend
npm install
```

### 4. Configure API Keys

Copy the `.env.example` file to `.env` and configure your keys:

```env
# Required for demo (get free keys)
ASI_ONE_API_KEY=your_asi_api_key_here
ONEINCH_API_KEY=your_1inch_api_key_here

# Optional for production
POLYGON_X402_KEY=your_polygon_key_here
POLYGONSCAN_API_KEY=your_polygonscan_api_key_here

# Risk Management Settings
DEFAULT_EXIT_THRESHOLD=85
DEFAULT_ALERT_THRESHOLD=60
MONITORING_INTERVAL_SECONDS=300
AUTO_EXIT_ENABLED=false
SAFE_HAVEN_ASSET=USDC
```

### 5. Run GuardianTrade

Start the backend agent:

```bash
cd agents
python guardian_agent.py
```

Start the frontend (in a new terminal):

```bash
cd frontend
npm run dev
```

Access the application at http://localhost:3000
Agent REST API available at http://localhost:8100

## 🔧 How It Works

### Step-by-Step Protection Process

1. **Wallet Connection**: User connects their own wallet address to GuardianTrade
2. **Initial Risk Scan**: Risk Monitoring Agent analyzes current portfolio and calculates baseline risk scores
3. **Continuous Monitoring**: Three specialized agents work together:
   - **Risk Monitor**: Tracks overall portfolio health and concentration risks
   - **Rug Pull Detector**: Scans for honeypots, liquidity drainage, and scam indicators
   - **Volatility Protector**: Monitors market correlations and flash crash patterns
4. **Real-time Risk Scoring**: Continuous 0-100 risk calculation based on multiple threat vectors
5. **Alert System**: Multi-tier alerts (Info → Warning → Alert → Critical) based on risk thresholds
6. **Automated Protection**: When critical thresholds exceeded (default: 85/100):
   - Emergency exit quotes generated via 1inch API
   - Automatic swaps executed to safe haven assets (USDC/USDT)
   - Polygon x402 handles the protective exit transactions
   - User funds moved to safety before major losses occur

### Risk Scoring Algorithm

GuardianTrade calculates comprehensive risk scores based on:

```python
Risk Components (0-100 scale):
├── Liquidity Risk (25 points)      - LP drainage detection
├── Holder Concentration (20 points) - Whale control analysis  
├── Contract Risk (20 points)        - Honeypot & vulnerability scanning
├── Volatility Risk (15 points)      - Price movement analysis
├── Whale Activity (10 points)       - Large transaction monitoring
└── Portfolio Concentration (10 points) - Position size analysis
```

### Alert Levels

- **0-30**: 🟢 Safe - Portfolio appears stable
- **30-50**: 🟡 Low Risk - Monitor positions  
- **50-75**: 🟠 Medium Risk - Consider reducing exposure
- **75-90**: 🔴 High Risk - Immediate attention required
- **90-100**: 🚨 Critical - Emergency exit recommended

## 🎮 Commands & Demo

### Risk Monitoring Commands

- `monitor 0x...` - Start continuous risk monitoring (alerts only)
- `protect 0x...` - Enable auto-protection mode with emergency exits
- `risk 0x...` - Get current risk assessment and breakdown  
- `exit 0x...` - Request emergency exit assistance
- `help` - Show available commands

### Demo Guide

#### 1. **Monitor Command (Passive Watching)**
```
monitor 0xeA42Ffd64A957c8e0fE3E0CD607B03ece40F678C
```
**Response:**
```
🛡️ GuardianTrade Monitoring Activated
Overall Risk Score: 🟢 0.0/100
Alert Level: Safe
Positions Monitored: 0

⚙️ Monitoring Settings:
• Alert Threshold: 60/100 (notifications only)
• No automatic actions - alerts only
📊 Status: Watching your portfolio for risks.
```

#### 2. **Protect Command (Active Guardian)**
```
protect 0xeA42Ffd64A957c8e0fE3E0CD607B03ece40F678C
```
**Response:**
```
🛡️ GuardianTrade Auto-Protection Activated
Overall Risk Score: 🟢 0.0/100

⚙️ Protection Settings:
• Exit Threshold: 85/100 ⚡ AUTO-EXIT ENABLED
• Emergency execution speed: < 30 seconds
🚨 AUTO-PROTECTION ACTIVE: I will automatically exit dangerous positions to USDC
```

#### 3. **Risk Assessment**
```
risk 0xeA42Ffd64A957c8e0fE3E0CD607B03ece40F678C
```
**Response:**
```
📊 Current Risk Assessment
Overall Risk Score: 🟢 0.0/100
Alert Level: Safe
Positions Analyzed: 0
✅ Low Risk - Portfolio appears stable
```

### Key Differences: Monitor vs Protect
| Feature | Monitor | Protect |
|---------|---------|---------|
| **Risk Analysis** | ✅ Real-time | ✅ Real-time |
| **Alerts** | ✅ Notifications | ✅ Notifications |
| **Emergency Exits** | ❌ Manual only | ✅ **Automatic** |
| **Response Time** | Manual | **Instant AI** |

## 📋 Partner Technologies

### ASI (Artificial Superintelligence)
- **Multi-Agent Coordination**: Specialized agents for different risk categories
- **Real-time Communication**: ASI One chat protocol for instant threat alerts
- **Scalable Architecture**: Leveraging ASI's framework for continuous monitoring

### 1inch Network
- **Portfolio Analysis**: Comprehensive wallet monitoring and risk assessment
- **Emergency Exits**: Optimal execution for protective swaps to safety
- **Cross-chain Coverage**: Protection across multiple blockchain networks

### Polygon x402
- **Automated Protection**: Direct execution of emergency exits when thresholds exceeded
- **Seamless Processing**: Instant protective swaps without manual intervention

## 🔒 Security & Risk Management

GuardianTrade focuses on **capital preservation** through:

- **Proactive Threat Detection**: Identify risks before they cause losses
- **Automated Emergency Response**: Exit dangerous positions automatically
- **Multi-Vector Analysis**: Comprehensive risk assessment from multiple angles
- **Real-time Monitoring**: Continuous surveillance of portfolio health
- **Safe Haven Exits**: Automatic conversion to stable assets during emergencies

## 🎯 What Makes GuardianTrade Different

**Traditional Crypto Trading**: React to losses after they happen
**GuardianTrade**: Prevent losses before they occur

- 🛡️ **Proactive Protection** vs Reactive Trading
- 🤖 **AI Risk Detection** vs Manual Analysis  
- ⚡ **Automated Exits** vs Manual Panic Selling
- 📊 **Real-time Monitoring** vs Periodic Checking
- 🎯 **Loss Prevention** vs Profit Maximization

## 🚨 Important Disclaimers

- GuardianTrade provides risk management tools, not financial advice
- Automated exits may result in opportunity costs during false alarms  
- Past performance does not guarantee future protection
- Users maintain full control over their funds and protection settings
- Emergency exits are designed to preserve capital, not maximize profits

## 📊 Protection Analytics

GuardianTrade tracks:
- **Capital Protected**: Total value saved through early exits
- **Threats Detected**: Number of risks identified and avoided
- **Response Time**: Speed from threat detection to protective action
- **Success Rate**: Percentage of successful risk avoidance
- **Close Calls**: Historical "near misses" prevented by protection

## 🏆 Innovation Lab Project

GuardianTrade is proudly developed as part of the **Innovation Lab** initiative, showcasing cutting-edge AI agent technology for real-world crypto protection applications.

### Project Classification
- **Category:** Innovation Lab
- **Type:** Hackathon Project  
- **Focus:** AI-Powered Risk Management
- **Technology Stack:** uAgents, MeTTa, Next.js, Web3

### Repository Structure
```
GuardianTrade/
├── agents/                 # Backend AI agents
│   ├── guardian_agent.py   # Main risk monitoring agent
│   ├── guardian_metta_agent.py # MeTTa reasoning agent
│   └── requirements.txt    # Python dependencies
├── frontend/              # ChatGPT-style web interface
│   ├── src/               # Next.js application
│   └── package.json       # Frontend dependencies
├── .env.example          # Environment configuration template
└── README.md             # This documentation
```

### Quick Start for Demos
```bash
# 1. Clone and setup
git clone <repository-url>
cd GuardianTrade

# 2. Backend setup
cd agents && pip install -r requirements.txt
cp ../.env.example .env  # Edit with your API keys
python guardian_agent.py

# 3. Frontend setup (new terminal)
cd frontend && npm install && npm run dev

# 4. Demo at http://localhost:3000
```

### Support & Documentation
- **Issues:** Report bugs and feature requests
- **Demo Videos:** Available in repository
- **API Documentation:** REST endpoints documented in code
- **Agent Addresses:** Listed in Agent Information section above

---

**GuardianTrade: Because the best trade is the one that doesn't lose your money.**

🛡️ *Your AI guardian is always watching, always protecting.*

*Built with ❤️ for the Innovation Lab Hackathon*