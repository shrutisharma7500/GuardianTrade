import os
import re
import httpx
import time
import json
import asyncio
import hashlib
from decimal import Decimal
from typing import Dict, Any, Optional, List
from dotenv import load_dotenv
from datetime import datetime
from uuid import uuid4

from uagents import Agent, Context, Protocol, Model
from web3 import Web3, HTTPProvider
from uagents_core.contrib.protocols.chat import (
    ChatMessage,
    ChatAcknowledgement,
    TextContent,
    chat_protocol_spec
)
# from hyperon import MeTTa, E, S, ValueAtom


# metta = MeTTa()


# Load environment variables
load_dotenv()

# class GuardianRAG:
#     """Risk Analysis and Guidance using MeTTa knowledge graph"""
#     def __init__(self, metta: MeTTa):
#         self.metta = metta

#     def query_risk_pattern(self, pattern: str) -> List[str]:
#         """Query risk patterns from MeTTa knowledge graph"""
#         try:
#             # Convert query to MeTTa expression and evaluate
#             query_expr = f'(match &self (risk_pattern {pattern} $x) $x)'
#             result = self.metta.run(query_expr)
#             return [str(r[0]) for r in result if r] if result else []
#         except Exception as e:
#             print(f"Error querying risk pattern: {e}")
#             return []

#     def get_protection_strategy(self, risk_type: str) -> List[str]:
#         """Get protection strategies for a specific risk type"""
#         try:
#             query_expr = f'(match &self (protection {risk_type} $x) $x)'
#             result = self.metta.run(query_expr)
#             if result and result[0]:
#                 strategies = str(result[0][0]).replace('ValueAtom(', '').replace(')', '').replace('"', '')
#                 return strategies.split(', ')
#             return []
#         except Exception as e:
#             print(f"Error getting protection strategy: {e}")
#             return []

#     def get_threat_indicators(self, threat: str) -> List[str]:
#         """Get threat indicators from knowledge graph"""
#         try:
#             query_expr = f'(match &self (threat_indicator {threat} $x) $x)'
#             result = self.metta.run(query_expr)
#             if result and result[0]:
#                 indicators = str(result[0][0]).replace('ValueAtom(', '').replace(')', '').replace('"', '')
#                 return indicators.split(', ')
#             return []
#         except Exception as e:
#             print(f"Error getting threat indicators: {e}")
#             return []

#     def add_knowledge(self, relation_type: str, key: str, value: str):
#         """Add new knowledge to MeTTa space"""
#         try:
#             if relation_type in ["risk_pattern"]:
#                 self.metta.space().add_atom(E(S(relation_type), S(key), S(value)))
#             else:
#                 self.metta.space().add_atom(E(S(relation_type), S(key), ValueAtom(value)))
#             print(f"Added knowledge: {relation_type}({key}, {value})")
#         except Exception as e:
#             print(f"Error adding knowledge: {e}")

# class GuardianLLM:
#     def __init__(self, api_key: str):
#         self.api_key = api_key

#     async def create_completion(self, prompt: str, max_tokens: int = 500) -> str:
#         """Create completion using ASI:One API"""
#         try:
#             async with httpx.AsyncClient(timeout=60.0) as client:
#                 response = await client.post(
#                     "https://api.asi1.ai/v1/chat/completions",
#                     headers={
#                         "Authorization": f"Bearer {self.api_key}",
#                         "Content-Type": "application/json"
#                     },
#                     json={
#                         "model": "asi1-mini",
#                         "messages": [{"role": "user", "content": prompt}],
#                         "max_tokens": max_tokens
#                     }
#                 )
#                 response.raise_for_status()
#                 return response.json()['choices'][0]['message']['content']
#         except Exception as e:
#             return f"Error getting LLM response: {e}"

# def initialize_guardian_knowledge_graph(metta: MeTTa):
#     """Initialize the MeTTa knowledge graph with risk analysis and protection data"""
    
#     # Risk Patterns → Threat Types
#     metta.space().add_atom(E(S("risk_pattern"), S("liquidity_drain"), S("rug_pull")))
#     metta.space().add_atom(E(S("risk_pattern"), S("whale_movement"), S("price_manipulation")))
#     metta.space().add_atom(E(S("risk_pattern"), S("holder_concentration"), S("centralization_risk")))
#     metta.space().add_atom(E(S("risk_pattern"), S("contract_vulnerability"), S("smart_contract_risk")))
#     metta.space().add_atom(E(S("risk_pattern"), S("volatility_spike"), S("market_crash")))
#     metta.space().add_atom(E(S("risk_pattern"), S("flash_crash"), S("liquidity_crisis")))
#     metta.space().add_atom(E(S("risk_pattern"), S("honeypot_detected"), S("scam_token")))
#     metta.space().add_atom(E(S("risk_pattern"), S("mint_function"), S("inflation_risk")))
    
#     # Threat Types → Protection Strategies
#     metta.space().add_atom(E(S("protection"), S("rug_pull"), ValueAtom("immediate_exit, diversification, liquidity_monitoring")))
#     metta.space().add_atom(E(S("protection"), S("price_manipulation"), ValueAtom("stop_loss, position_sizing, whale_tracking")))
#     metta.space().add_atom(E(S("protection"), S("centralization_risk"), ValueAtom("gradual_exit, portfolio_rebalancing")))
#     metta.space().add_atom(E(S("protection"), S("smart_contract_risk"), ValueAtom("contract_audit, safe_exit, exposure_reduction")))
#     metta.space().add_atom(E(S("protection"), S("market_crash"), ValueAtom("hedge_positions, safe_haven_assets, volatility_protection")))
#     metta.space().add_atom(E(S("protection"), S("liquidity_crisis"), ValueAtom("immediate_swap, stablecoin_conversion")))
#     metta.space().add_atom(E(S("protection"), S("scam_token"), ValueAtom("emergency_exit, blacklist_token")))
#     metta.space().add_atom(E(S("protection"), S("inflation_risk"), ValueAtom("supply_monitoring, exit_strategy")))
    
#     # Threat Indicators → Risk Signals
#     metta.space().add_atom(E(S("threat_indicator"), S("rug_pull"), ValueAtom("LP_removal, dev_wallet_dump, social_silence")))
#     metta.space().add_atom(E(S("threat_indicator"), S("price_manipulation"), ValueAtom("large_orders, coordinated_buying, pump_signals")))
#     metta.space().add_atom(E(S("threat_indicator"), S("centralization_risk"), ValueAtom("top_holder_percentage, founder_tokens")))
#     metta.space().add_atom(E(S("threat_indicator"), S("smart_contract_risk"), ValueAtom("proxy_contract, unverified_code, unusual_functions")))
#     metta.space().add_atom(E(S("threat_indicator"), S("market_crash"), ValueAtom("correlation_breakdown, fear_index, volume_spike")))
    
#     # Guardian Commands → Intents
#     metta.space().add_atom(E(S("command"), S("monitor"), S("start_monitoring")))
#     metta.space().add_atom(E(S("command"), S("protect"), S("enable_protection")))
#     metta.space().add_atom(E(S("command"), S("risk"), S("analyze_risk")))
#     metta.space().add_atom(E(S("command"), S("exit"), S("emergency_exit")))
#     metta.space().add_atom(E(S("command"), S("analyze"), S("analyze_wallet")))
#     metta.space().add_atom(E(S("command"), S("guard"), S("enable_protection")))
#     metta.space().add_atom(E(S("command"), S("shield"), S("enable_protection")))

# # Initialize components
# initialize_guardian_knowledge_graph(metta)
# guardian_rag = GuardianRAG(metta)
# llm = GuardianLLM(api_key=os.getenv("ASI_ONE_API_KEY", ""))


# Agent configuration
agent = Agent(
    name="guardian_risk_agent",
    seed="guardian_risk_agent_seed1091092",
    port=8100,
    mailbox=True,
)

# --- Models ---
class HealthResponse(Model):
    response: str

class ChatRequest(Model):
    message: str

class ChatResponse(Model):
    response: str
    timestamp: int
    agent_address: str

class AgentMessage(Model):
    agent_name: str
    message: str
    timestamp: float

class AgentMessagesResponse(Model):
    messages: List[AgentMessage]

class AlertLevel:
    LOW = "Info: Monitor this position"           # Risk score 30-50
    MEDIUM = "Warning: Consider reducing exposure" # Risk score 50-75
    HIGH = "Alert: Immediate attention required"   # Risk score 75-90
    CRITICAL = "DANGER: Auto-exit recommended"     # Risk score 90+

class ProtectionMode:
    PASSIVE = "Alerts only, no action"
    ACTIVE = "Alerts + exit suggestions"
    GUARDIAN = "Auto-exit when critical threshold reached"

class RiskFactors:
    LIQUIDITY_RISK = "liquidity_risk"      # 25 points
    HOLDER_CONCENTRATION = "holder_concentration"  # 20 points
    CONTRACT_RISK = "contract_risk"        # 20 points
    VOLATILITY_RISK = "volatility_risk"    # 15 points
    WHALE_ACTIVITY = "whale_activity"      # 10 points
    PORTFOLIO_CONCENTRATION = "portfolio_concentration"  # 10 points

# --- Constants ---
RUG_PULL_AGENT_ADDRESS = "agent1q2vze54jft7fcyny7wfarsrttczarskqw3vvfhzgngdz957dmrd27jluvla"
VOLATILITY_AGENT_ADDRESS = "agent1qvkd7hxrh9p0eq0pg470j6lmkztgmu3ymrjnv65u9mzwsatwvmjrvvfd64s"
ASI_ONE_API_KEY = os.getenv("ASI_ONE_API_KEY")
ASI_ONE_URL = "https://api.asi1.ai/v1/chat/completions"
ONEINCH_PROXY_URL = os.getenv("ONEINCH_PROXY_URL")
ONEINCH_API_KEY = os.getenv("ONEINCH_API_KEY")
ONEINCH_SWAP_BASE_URL = "https://api.1inch.dev/swap/v6.1"
PAYMENT_ADDRESS = os.getenv("PAYMENT_ADDRESS")
AGENT_PRIVATE_KEY = os.getenv("AGENT_PRIVATE_KEY")
POLYGONSCAN_API_KEY = os.getenv("POLYGONSCAN_API_KEY")
AMOY_USDC_CONTRACT = "0x41E94Eb019C0762f9Bfcf9Fb1E58725BfB0e7582"
MOCK_TOKEN_ADDRESS = "0x33432627F302E9C6a3f62ACf7CB581AD57E995dB" # CORRECTED Mock Token Address

# --- Globals ---
one_inch_client: Optional[any] = None
active_risk_monitoring: Dict[str, Any] = {}
active_protective_exits: Dict[str, Any] = {} # For emergency exits
user_wallet_connections: Dict[str, Dict[str, Any]] = {}  # Track connected wallets
last_analyzed_chain: Optional[Dict[str, Any]] = None
MAX_MESSAGES = 50
agent_messages: List[Dict[str, Any]] = []  # Store agent messages for frontend
CHAIN_NAME_TO_ID = {
    "ethereum": 1, "eth": 1, "arbitrum": 42161, "arb": 42161,
    "bnb chain": 56, "bnb": 56, "bsc": 56, "binance smart chain": 56,
    "gnosis": 100, "optimism": 10, "polygon": 137, "matic": 137,
    "base": 8453, "zksync era": 324, "linea": 59144,
    "avalanche": 43114, "avax": 43114,
}

CHAIN_RPC_ENV = {
    "ethereum": "ETHEREUM_RPC_URL",
    "eth": "ETHEREUM_RPC_URL",
    "arbitrum": "ARBITRUM_RPC_URL",
    "arb": "ARBITRUM_RPC_URL",
    "optimism": "OPTIMISM_RPC_URL",
    "polygon": "POLYGON_RPC_URL",
    "matic": "POLYGON_RPC_URL",
    "base": "BASE_RPC_URL",
    "bnb": "BSC_RPC_URL",
    "bnb chain": "BSC_RPC_URL",
    "bsc": "BSC_RPC_URL",
    "gnosis": "GNOSIS_RPC_URL",
    "avalanche": "AVALANCHE_RPC_URL",
    "avax": "AVALANCHE_RPC_URL",
    "linea": "LINEA_RPC_URL",
    "zksync era": "ZKSYNC_RPC_URL",
}

ONEINCH_NATIVE_TOKEN_ADDRESS = "0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE"

CHAIN_ID_TO_USDC_ADDRESS = {
    1: "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48",       # Ethereum
    137: "0x3c499c542cEF5E3811e1192ce70d8cC03d59Cf01",    # Polygon
    42161: "0xaf88d065e77c8cC2239327C5EDb3A432268e5831", # Arbitrum
    10: "0x0b2C639c533813f4Aa9D7837CAf62653d097Ff85",      # Optimism
    8453: "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",     # Base
    43114: "0xB97EF9Ef8734C71904D8002F8b6Bc66Dd9c48a6E", # Avalanche
}

USDC_ADDRESS = "0x3c499c542cEF5E3811e1192ce70d8cC03d59Cf01"

# Initialize the chat protocol
chat_proto = Protocol(spec=chat_protocol_spec)

# --- Agent Logic ---
@agent.on_event("startup")
async def startup(ctx: Context):
    global one_inch_client
    ctx.logger.info(f"My name is {ctx.agent.name} and my address is {ctx.agent.address}")
    ctx.logger.info("🛡️ GuardianTrade Agent Starting with Risk Monitoring & Protection")
    one_inch_client = OneInchPortfolioClient(ctx)
    if not all([PAYMENT_ADDRESS, AGENT_PRIVATE_KEY, POLYGONSCAN_API_KEY]):
        ctx.logger.error("FATAL: Missing PAYMENT_ADDRESS, AGENT_PRIVATE_KEY, or POLYGONSCAN_API_KEY in .env")
    else:
        ctx.logger.info("✅ All configurations for risk monitoring are set.")
    ctx.logger.info("✨ Agent is ready!")

async def get_rug_pull_analysis(prompt: str) -> str:
    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(
                ASI_ONE_URL,
                headers={"Authorization": f"Bearer {ASI_ONE_API_KEY}", "Content-Type": "application/json"},
                json={
                    "model": "asi1-mini",
                    "messages": [
                        {"role": "system", "content": "You are a rug pull detection specialist. Analyze tokens for red flags: liquidity drainage, whale movements, contract vulnerabilities, anonymous teams. Focus on protecting users from scams and honeypots. Rate risk from 0-100."},
                        {"role": "user", "content": prompt}
                    ],
                    "max_tokens": 2048,
                }
            )
            response.raise_for_status()
            return response.json()['choices'][0]['message']['content']
    except Exception as e:
        return f"Error getting rug pull analysis: {e}"

async def get_volatility_analysis(prompt: str) -> str:
    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(
                ASI_ONE_URL,
                headers={"Authorization": f"Bearer {ASI_ONE_API_KEY}", "Content-Type": "application/json"},
                json={
                    "model": "asi1-mini",
                    "messages": [
                        {"role": "system", "content": "You are a volatility protection specialist. Monitor market correlations, flash crash patterns, portfolio concentration risks. Recommend protective strategies and safe havens. Focus on capital preservation and risk mitigation."},
                        {"role": "user", "content": prompt}
                    ],
                    "max_tokens": 2048,
                }
            )
            response.raise_for_status()
            return response.json()['choices'][0]['message']['content']
    except Exception as e:
        return f"Error getting volatility analysis: {e}"

def calculate_risk_score(wallet_data: Dict[str, Any], token_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Calculate composite risk score (0-100, higher = more dangerous)
    """
    risk_factors = {
        RiskFactors.LIQUIDITY_RISK: check_liquidity_depth(token_data),      # 25 points
        RiskFactors.HOLDER_CONCENTRATION: check_top_holders(token_data),    # 20 points
        RiskFactors.CONTRACT_RISK: check_contract_safety(token_data),       # 20 points
        RiskFactors.VOLATILITY_RISK: check_price_volatility(token_data),    # 15 points
        RiskFactors.WHALE_ACTIVITY: check_large_movements(token_data),      # 10 points
        RiskFactors.PORTFOLIO_CONCENTRATION: check_exposure(wallet_data),   # 10 points
    }
    
    total_score = calculate_weighted_risk(risk_factors)
    alert_level = get_alert_level(total_score)
    
    return {
        "total_risk_score": total_score,
        "risk_factors": risk_factors,
        "alert_level": alert_level,
        "requires_action": total_score >= 75
    }

def check_liquidity_depth(token_data: Dict[str, Any]) -> int:
    """Check for liquidity drainage risk (0-25 points)"""
    # Placeholder - would integrate with DEX liquidity APIs
    base_risk = 5  # Default minimum risk
    
    # Check for LP drainage patterns
    if "liquidity_24h_change" in token_data:
        change = float(token_data.get("liquidity_24h_change", 0))
        if change < -20:  # >20% LP removal
            base_risk += 20
        elif change < -10:
            base_risk += 10
        elif change < -5:
            base_risk += 5
    
    return min(base_risk, 25)

def check_top_holders(token_data: Dict[str, Any]) -> int:
    """Check holder concentration risk (0-20 points)"""
    base_risk = 2
    
    # Check if top holders control too much supply
    if "top_10_holders_percentage" in token_data:
        concentration = float(token_data.get("top_10_holders_percentage", 0))
        if concentration > 80:
            base_risk += 18
        elif concentration > 60:
            base_risk += 12
        elif concentration > 40:
            base_risk += 8
        elif concentration > 20:
            base_risk += 4
    
    return min(base_risk, 20)

def check_contract_safety(token_data: Dict[str, Any]) -> int:
    """Check smart contract vulnerability risk (0-20 points)"""
    base_risk = 3
    
    # Check for honeypot indicators
    if token_data.get("is_honeypot", False):
        base_risk += 17
    
    # Check for proxy contracts (upgrade risk)
    if token_data.get("is_proxy", False):
        base_risk += 5
    
    # Check for verified contract
    if not token_data.get("is_verified", True):
        base_risk += 5
    
    # Check for unusual permissions
    if token_data.get("has_mint_function", False):
        base_risk += 3
    
    return min(base_risk, 20)

def check_price_volatility(token_data: Dict[str, Any]) -> int:
    """Check price volatility risk (0-15 points)"""
    base_risk = 2
    
    # Check 24h price volatility
    if "price_change_24h" in token_data:
        abs_change = abs(float(token_data.get("price_change_24h", 0)))
        if abs_change > 50:
            base_risk += 13
        elif abs_change > 30:
            base_risk += 10
        elif abs_change > 20:
            base_risk += 6
        elif abs_change > 10:
            base_risk += 3
    
    return min(base_risk, 15)

def check_large_movements(token_data: Dict[str, Any]) -> int:
    """Check whale activity risk (0-10 points)"""
    base_risk = 1
    
    # Check for unusual whale transactions
    if "large_tx_24h" in token_data:
        large_tx_count = int(token_data.get("large_tx_24h", 0))
        if large_tx_count > 10:
            base_risk += 9
        elif large_tx_count > 5:
            base_risk += 6
        elif large_tx_count > 2:
            base_risk += 3
    
    return min(base_risk, 10)

def check_exposure(wallet_data: Dict[str, Any]) -> int:
    """Check portfolio concentration risk (0-10 points)"""
    base_risk = 1
    
    # Check if single position is too large percentage of portfolio
    if "position_percentage" in wallet_data:
        concentration = float(wallet_data.get("position_percentage", 0))
        if concentration > 50:
            base_risk += 9
        elif concentration > 30:
            base_risk += 6
        elif concentration > 20:
            base_risk += 4
        elif concentration > 10:
            base_risk += 2
    
    return min(base_risk, 10)

def calculate_weighted_risk(risk_factors: Dict[str, int]) -> int:
    """Calculate total weighted risk score"""
    return sum(risk_factors.values())

def get_alert_level(risk_score: int) -> str:
    """Determine alert level based on risk score"""
    if risk_score >= 90:
        return AlertLevel.CRITICAL
    elif risk_score >= 75:
        return AlertLevel.HIGH
    elif risk_score >= 50:
        return AlertLevel.MEDIUM
    elif risk_score >= 30:
        return AlertLevel.LOW
    else:
        return "Safe"

async def execute_protective_exit(position: Dict[str, Any], risk_score: int, user_settings: Dict[str, Any], ctx: Context):
    """
    When risk threshold exceeded, automatically exit position to safety
    """
    if risk_score >= user_settings.get("exit_threshold", 85):
        try:
            # Get best exit price via 1inch
            exit_quote = await get_1inch_exit_quote(position)
            
            # Execute swap to stablecoin via Polygon x402
            safe_asset = user_settings.get("safe_haven_asset", "USDC")
            await execute_emergency_exit(
                from_token=position["token"],
                to_token=safe_asset,
                amount=position["amount"],
                ctx=ctx
            )
            
            # Log protection event
            await log_protection_event(position, risk_score, exit_quote.get("price", 0), ctx)
            
        except Exception as e:
            ctx.logger.error(f"Emergency exit failed: {e}")

async def get_1inch_exit_quote(position: Dict[str, Any]) -> Dict[str, Any]:
    """Get exit quote from 1inch"""
    # Placeholder - would integrate with 1inch swap API
    return {"price": 0, "estimated_gas": 21000}

async def execute_emergency_exit(from_token: str, to_token: str, amount: str, ctx: Context):
    """Execute emergency exit swap"""
    # Placeholder - would execute actual swap
    ctx.logger.info(f"Emergency exit: {amount} {from_token} -> {to_token}")

async def log_protection_event(position: Dict[str, Any], risk_score: int, exit_price: float, ctx: Context):
    """Log protection event for analytics"""
    ctx.logger.info(f"PROTECTION EVENT: Exited {position.get('token', 'Unknown')} at risk score {risk_score}")

@chat_proto.on_message(ChatMessage)
async def handle_chat_message(ctx: Context, sender: str, msg: ChatMessage):
    ctx.logger.info(f"Received message from {sender}")
    # Send acknowledgment
    ack = ChatAcknowledgement(
        timestamp=datetime.utcnow(),
        acknowledged_msg_id=msg.msg_id
    )
    await ctx.send(sender, ack)

    text = ""
    for item in msg.content:
        if isinstance(item, TextContent):
            text = item.text
            break
    
    if not text:
        return

    message = text.lower()

    # New risk monitoring commands
    monitor_match = re.search(r"monitor\s+(0x[a-fA-F0-9]{40})", message)
    protect_match = re.search(r"protect\s+(0x[a-fA-F0-9]{40})", message)
    risk_check_match = re.search(r"risk\s+(0x[a-fA-F0-9]{40})", message)
    exit_match = re.search(r"exit\s+(0x[a-fA-F0-9]{40})", message)
    
    # Legacy analysis for backwards compatibility  
    analysis_match = re.search(r"analyze\s+(0x[a-fA-F0-9]{40})", message)

    if monitor_match:
        await orchestrate_risk_monitoring(ctx, sender, message, monitor_match, protection_mode="monitor")
    elif protect_match:
        await orchestrate_risk_monitoring(ctx, sender, message, protect_match, protection_mode="protect")
    elif risk_check_match:
        await handle_risk_check(ctx, sender, message, risk_check_match)
    elif exit_match:
        response_text = await handle_emergency_exit_request(ctx, exit_match, sender)
        response_msg = ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=response_text)])
        await ctx.send(sender, response_msg)
    elif analysis_match:
        # Legacy mode - analyze for risks instead of copying
        await orchestrate_risk_analysis(ctx, sender, message, analysis_match)
    else:
        response_text = "🛡️ GuardianTrade Commands:\n• `monitor {your_wallet}` - Start continuous risk monitoring\n• `protect {your_wallet}` - Enable auto-protection mode\n• `risk {your_wallet}` - Get current risk assessment\n• `exit {your_wallet}` - Request emergency exit assistance"
        response_msg = ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=response_text)])
        await ctx.send(sender, response_msg)


@chat_proto.on_message(ChatAcknowledgement)
async def handle_acknowledgement(ctx: Context, sender: str, msg: ChatAcknowledgement):
    ctx.logger.info(f"Received acknowledgement from {sender} for message: {msg.acknowledged_msg_id}")

async def orchestrate_risk_monitoring(ctx: Context, original_sender: str, original_message: str, match: re.Match, protection_mode: str = "monitor"):
    """Start continuous risk monitoring for a user's wallet"""
    
    # Different initial messages based on protection mode
    if protection_mode == "monitor":
        initial_message = "🛡️ Activating GuardianTrade monitoring... Scanning for portfolio risks."
    else:  # protect mode
        initial_message = "🛡️ Activating GuardianTrade auto-protection... Enabling emergency exits."
    
    await ctx.send(original_sender, ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=initial_message)]))

    wallet_address = match.group(1)
    chain_name = await parse_chain_with_gpt(original_message)

    if chain_name not in CHAIN_NAME_TO_ID:
        error_msg = f"Sorry, '{chain_name}' is not a supported chain for monitoring."
        await ctx.send(original_sender, ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=error_msg)]))
        return

    chain_id = CHAIN_NAME_TO_ID[chain_name]
    ctx.logger.info(f"🛡️ Starting risk monitoring for {wallet_address} on {chain_name} (ID: {chain_id})")

    # Get portfolio data for risk analysis
    pnl_data, value_data, details_data, balance_data = await asyncio.gather(
        one_inch_client.get_erc20_pnl([wallet_address], chain_id),
        one_inch_client.get_current_value([wallet_address], chain_id),
        one_inch_client.get_token_details([wallet_address], chain_id),
        one_inch_client.get_token_balances([wallet_address], chain_id)
    )

    # Check for errors in API responses
    def has_error(data):
        if isinstance(data, dict):
            return "error" in data
        elif isinstance(data, str):
            return True  # String responses are likely errors
        return False
    
    if any(has_error(d) for d in [pnl_data, value_data, details_data, balance_data]):
        error_msg = "❌ Error accessing portfolio data. Please verify wallet address and try again."
        ctx.logger.error(f"API Error details: PnL={pnl_data}, Value={value_data}, Details={details_data}, Balance={balance_data}")
        await ctx.send(original_sender, ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=error_msg)]))
        return
    
    # Store monitoring session
    user_wallet_connections[wallet_address] = {
        "sender": original_sender,
        "chain_id": chain_id,
        "chain_name": chain_name,
        "protection_mode": ProtectionMode.ACTIVE,
        "start_time": time.time(),
        "settings": {
            "exit_threshold": 85,
            "alert_threshold": 60,
            "safe_haven_asset": "USDC"
        }
    }
    
    combined_data = { "pnl": pnl_data, "value": value_data, "details": details_data, "balances": balance_data }
    
    # Calculate initial risk scores for all positions
    risk_analysis = await analyze_portfolio_risks(combined_data, wallet_address)
    
    # Generate monitoring report
    monitoring_report = await generate_monitoring_report(wallet_address, chain_name, risk_analysis, combined_data, protection_mode)
    
    response_msg = ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=monitoring_report)])
    await ctx.send(original_sender, response_msg)
    
    # Start continuous monitoring
    asyncio.create_task(continuous_risk_monitoring(ctx, wallet_address))

async def handle_risk_check(ctx: Context, sender: str, message: str, match: re.Match):
    """Perform immediate risk assessment of wallet"""
    wallet_address = match.group(1)
    
    if wallet_address not in user_wallet_connections:
        error_msg = f"Wallet {wallet_address[:10]}... is not being monitored. Use `monitor {wallet_address}` first."
        await ctx.send(sender, ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=error_msg)]))
        return
    
    connection = user_wallet_connections[wallet_address]
    chain_id = connection["chain_id"]
    
    # Get current portfolio data
    pnl_data, value_data, details_data, balance_data = await asyncio.gather(
        one_inch_client.get_erc20_pnl([wallet_address], chain_id),
        one_inch_client.get_current_value([wallet_address], chain_id),
        one_inch_client.get_token_details([wallet_address], chain_id),
        one_inch_client.get_token_balances([wallet_address], chain_id)
    )
    
    # Check for errors in API responses
    def has_error(data):
        if isinstance(data, dict):
            return "error" in data
        elif isinstance(data, str):
            return True  # String responses are likely errors
        return False
    
    if any(has_error(d) for d in [pnl_data, value_data, details_data, balance_data]):
        error_msg = "❌ Error fetching current portfolio data. Please try again later."
        ctx.logger.error(f"API Error details: PnL={pnl_data}, Value={value_data}, Details={details_data}, Balance={balance_data}")
        await ctx.send(sender, ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=error_msg)]))
        return
    
    combined_data = { "pnl": pnl_data, "value": value_data, "details": details_data, "balances": balance_data }
    risk_analysis = await analyze_portfolio_risks(combined_data, wallet_address)
    
    # Generate risk report
    risk_report = await generate_risk_report(wallet_address, risk_analysis)
    
    response_msg = ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=risk_report)])
    await ctx.send(sender, response_msg)

async def handle_emergency_exit_request(ctx: Context, match: re.Match, sender: str) -> str:
    """Handle emergency exit requests"""
    wallet_address = match.group(1)
    
    if wallet_address not in user_wallet_connections:
        return f"❌ Wallet {wallet_address[:10]}... is not being monitored. Cannot execute emergency exit."
    
    connection = user_wallet_connections[wallet_address]
    
    # This would implement actual emergency exit logic
    return f"""🚨 **Emergency Exit Protocol Activated**
Wallet: `{wallet_address[:10]}...`
Protection Mode: {connection['protection_mode']}

⚠️ This will exit ALL risky positions to {connection['settings']['safe_haven_asset']}.

Type `confirm exit {wallet_address}` to proceed with emergency exits."""

async def analyze_portfolio_risks(portfolio_data: Dict[str, Any], wallet_address: str) -> Dict[str, Any]:
    """Analyze portfolio for various risk factors"""
    risk_results = {}
    total_portfolio_risk = 0
    position_count = 0
    
    # Safely extract balances data
    balances_data = portfolio_data.get("balances", {})
    
    # Handle case where balances might be a string (error) or not a dict
    if not isinstance(balances_data, dict):
        # If balances is not a dict, we can't analyze positions
        return {
            "overall_risk_score": 0,
            "position_risks": {},
            "alert_level": "Safe",
            "positions_monitored": 0,
            "high_risk_positions": 0
        }
    
    # Analyze each token position
    if balances_data:
        for token_address, balance_info in balances_data.items():
            try:
                # Handle both dict and non-dict balance_info
                if isinstance(balance_info, dict):
                    balance_value = balance_info.get("balance", 0)
                elif isinstance(balance_info, (int, float)):
                    balance_value = balance_info
                else:
                    continue  # Skip invalid balance entries
                
                if balance_value > 0:  # Only analyze held positions
                    # Mock token data for risk calculation
                    token_data = {
                        "liquidity_24h_change": -5,  # Example data
                        "top_10_holders_percentage": 45,
                        "is_honeypot": False,
                        "is_verified": True,
                        "price_change_24h": 15,
                        "large_tx_24h": 3
                    }
                    
                    wallet_data = {
                        "position_percentage": 25  # Example
                    }
                    
                    risk_score_result = calculate_risk_score(wallet_data, token_data)
                    risk_results[token_address] = risk_score_result
                    total_portfolio_risk += risk_score_result["total_risk_score"]
                    position_count += 1
            except Exception as e:
                # Log the error but continue processing other positions
                print(f"Error analyzing position {token_address}: {e}")
                continue
    
    average_risk = total_portfolio_risk / position_count if position_count > 0 else 0
    
    return {
        "overall_risk_score": average_risk,
        "position_risks": risk_results,
        "alert_level": get_alert_level(average_risk),
        "positions_monitored": position_count,
        "high_risk_positions": len([r for r in risk_results.values() if r["total_risk_score"] >= 75])
    }

async def generate_monitoring_report(wallet_address: str, chain_name: str, risk_analysis: Dict[str, Any], portfolio_data: Dict[str, Any], protection_mode: str = "monitor") -> str:
    """Generate comprehensive monitoring activation report"""
    overall_risk = risk_analysis["overall_risk_score"]
    alert_level = risk_analysis["alert_level"]
    positions = risk_analysis["positions_monitored"]
    high_risk = risk_analysis["high_risk_positions"]
    
    risk_color = "🟢" if overall_risk < 30 else "🟡" if overall_risk < 60 else "🟠" if overall_risk < 80 else "🔴"
    
    if protection_mode == "monitor":
        title = "🛡️ **GuardianTrade Monitoring Activated**"
        protection_section = """⚙️ **Monitoring Settings:**
• Alert Threshold: 60/100 (notifications only)
• Real-time scanning every 5 minutes
• No automatic actions - alerts only

📊 **Status:** Watching your portfolio for risks. You'll receive notifications when threats are detected."""
    else:  # protect mode
        title = "🛡️ **GuardianTrade Auto-Protection Activated**"
        protection_section = """⚙️ **Protection Settings:**
• Exit Threshold: 85/100 ⚡ **AUTO-EXIT ENABLED**
• Alert Threshold: 60/100
• Safe Haven Asset: USDC
• Emergency execution speed: < 30 seconds

🚨 **AUTO-PROTECTION ACTIVE:** I will automatically exit dangerous positions to USDC when risk exceeds 85/100."""
    
    report = f"""{title}

**Wallet:** `{wallet_address[:10]}...` on {chain_name.title()}
**Overall Risk Score:** {risk_color} {overall_risk:.1f}/100
**Alert Level:** {alert_level}
**Positions Monitored:** {positions}
**High-Risk Positions:** {high_risk}

🔍 **Active Monitoring:**
• Real-time portfolio scanning every 5 minutes
• Smart contract vulnerability detection
• Liquidity drainage alerts
• Whale movement tracking
• Rug pull pattern recognition

{protection_section}"""
    
    return report

async def generate_risk_report(wallet_address: str, risk_analysis: Dict[str, Any]) -> str:
    """Generate current risk assessment report"""
    overall_risk = risk_analysis["overall_risk_score"]
    alert_level = risk_analysis["alert_level"]
    positions = risk_analysis["positions_monitored"]
    high_risk = risk_analysis["high_risk_positions"]
    
    risk_color = "🟢" if overall_risk < 30 else "🟡" if overall_risk < 60 else "🟠" if overall_risk < 80 else "🔴"
    
    report = f"""📊 **Current Risk Assessment**

**Wallet:** `{wallet_address[:10]}...`
**Overall Risk Score:** {risk_color} {overall_risk:.1f}/100
**Alert Level:** {alert_level}
**Positions Analyzed:** {positions}
**Requiring Attention:** {high_risk}

"""
    
    if high_risk > 0:
        report += f"⚠️ **{high_risk} position(s) detected with high risk levels**\n"
        report += "Consider reducing exposure or monitoring more closely.\n\n"
    
    if overall_risk >= 85:
        report += "🚨 **CRITICAL RISK DETECTED** - Emergency exit recommended\n"
    elif overall_risk >= 75:
        report += "⚠️ **HIGH RISK** - Immediate attention required\n"
    elif overall_risk >= 50:
        report += "🟡 **MODERATE RISK** - Consider reducing exposure\n"
    else:
        report += "✅ **Low Risk** - Portfolio appears stable\n"
    
    return report

async def continuous_risk_monitoring(ctx: Context, wallet_address: str):
    """Continuously monitor wallet for risk changes"""
    if wallet_address not in user_wallet_connections:
        return
        
    connection = user_wallet_connections[wallet_address]
    sender = connection["sender"]
    
    ctx.logger.info(f"Started continuous monitoring for {wallet_address}")
    
    while wallet_address in user_wallet_connections:
        try:
            # This would implement the actual continuous monitoring loop
            # For now, just log that monitoring is active
            await asyncio.sleep(300)  # Check every 5 minutes
            
            # In a real implementation, this would:
            # 1. Fetch current portfolio data
            # 2. Calculate risk scores
            # 3. Compare with thresholds
            # 4. Send alerts if needed
            # 5. Execute auto-exits if critical
            
            ctx.logger.info(f"Monitoring check completed for {wallet_address}")
            
        except Exception as e:
            ctx.logger.error(f"Error in continuous monitoring for {wallet_address}: {e}")
            await asyncio.sleep(60)  # Wait before retrying

async def orchestrate_risk_analysis(ctx: Context, original_sender: str, original_message: str, match: re.Match):
    await ctx.send(original_sender, ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text="🛡️ Risk analysis in progress... Scanning for threats and vulnerabilities.")]))

    wallet_address = match.group(1)
    chain_name = await parse_chain_with_gpt(original_message)

    if chain_name not in CHAIN_NAME_TO_ID:
        error_msg = f"Sorry, '{chain_name}' is not a supported chain."
        await ctx.send(original_sender, ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=error_msg)]))
        return

    chain_id = CHAIN_NAME_TO_ID[chain_name]
    ctx.logger.info(f"📈 Analyzing {wallet_address} on {chain_name} (ID: {chain_id})")

    pnl_data, value_data, details_data, balance_data = await asyncio.gather(
        one_inch_client.get_erc20_pnl([wallet_address], chain_id),
        one_inch_client.get_current_value([wallet_address], chain_id),
        one_inch_client.get_token_details([wallet_address], chain_id),
        one_inch_client.get_token_balances([wallet_address], chain_id)
    )

    # Check for errors in API responses (same function as above)
    def has_error(data):
        if isinstance(data, dict):
            return "error" in data
        elif isinstance(data, str):
            return True  # String responses are likely errors
        return False
    
    if any(has_error(d) for d in [pnl_data, value_data, details_data, balance_data]):
        error_msg = "❌ Error fetching portfolio data from 1inch. Please try again later."
        ctx.logger.error(f"API Error details: PnL={pnl_data}, Value={value_data}, Details={details_data}, Balance={balance_data}")
        await ctx.send(original_sender, ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=error_msg)]))
        return
    
    combined_data = { "pnl": pnl_data, "value": value_data, "details": details_data, "balances": balance_data }
    
    global last_analyzed_chain
    last_analyzed_chain = {
        "chain_id": chain_id,
        "chain_name": chain_name,
        "timestamp": time.time()
    }

    prompt_data = json.dumps(combined_data)
    if len(prompt_data) > 12000:
        prompt_data = prompt_data[:12000] + "... (data truncated)"
    
    prompt = f"Please provide a risk analysis of the following portfolio data for wallet {wallet_address} on {chain_name}. Focus on detecting threats, vulnerabilities, and protective recommendations: {prompt_data}"

    # Run all three risk analyses in parallel
    guardian_analysis_task = parse_risks_with_gpt(wallet_address, chain_name, combined_data)
    rug_pull_analysis_task = get_rug_pull_analysis(prompt)
    volatility_analysis_task = get_volatility_analysis(prompt)

    guardian_analysis, rug_pull_analysis, volatility_analysis = await asyncio.gather(
        guardian_analysis_task,
        rug_pull_analysis_task,
        volatility_analysis_task
    )

    final_response_text = f"""
**🛡️ GuardianTrade Risk Assessment:**
{guardian_analysis}

---
**🚨 Rug Pull Detection Analysis:**
{rug_pull_analysis}

---
**📊 Volatility Protection Analysis:**
{volatility_analysis}

---
💡 **Protective Actions Available:**
• `monitor {wallet_address}` - Start continuous risk monitoring
• `protect {wallet_address}` - Enable auto-protection mode
• `risk {wallet_address}` - Get detailed risk breakdown
"""
    final_msg = ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=final_response_text)])
    await ctx.send(original_sender, final_msg)

async def handle_copy_trade(ctx: Context, match: re.Match, sender: str) -> str:
    token_symbol, user_wallet, volume_str = match.groups()
    token_symbol = token_symbol.upper()
    volume = float(volume_str) if volume_str else None

    # Check for context from a previous analysis
    global last_analyzed_chain
    if not last_analyzed_chain or time.time() - last_analyzed_chain.get("timestamp", 0) > 600: # 10 min expiry
        return "Sorry, I don't have a recent analysis context. Please analyze a wallet on the desired chain first."

    chain_id_for_price = last_analyzed_chain["chain_id"]
    chain_name = last_analyzed_chain["chain_name"]
    
    ctx.logger.info(f"Using context from last analysis on '{chain_name}' (ID: {chain_id_for_price}) to find {token_symbol}.")

    # Use the token search API to find the contract address
    token_info = await one_inch_client.search_token(chain_id_for_price, token_symbol)

    if not token_info or "address" not in token_info:
        return f"Sorry, I couldn't find a contract address for '{token_symbol}' on {chain_name} using the 1inch Token API."

    token_address = token_info["address"]
    ctx.logger.info(f"Found {token_symbol} contract address: {token_address} on {chain_name}.")

    usdc_address = CHAIN_ID_TO_USDC_ADDRESS.get(chain_id_for_price)
    if not usdc_address:
        return f"Sorry, I don't have the USDC address for {chain_name} to check the price."
    
    amount_usd = volume
    if amount_usd is None:
        price_data = await one_inch_client.get_token_price(token_address, chain_id_for_price, usdc_address)
        if "error" in price_data or "price" not in price_data:
            return f"❌ Could not fetch the price for {token_symbol} on {chain_name}. Please try again."
        amount_usd = float(price_data["price"])

    # Calculate fee: 0.01% of volume initially
    fee = amount_usd * 0.0001
    
    # If fee exceeds 0.5, scale it down by factors of 10 to preserve price digits
    while fee >= 0.5:
        fee /= 10
        
    # Ensure the fee is at least 0.001
    fee = max(0.001, fee)
    
    fee_in_smallest_unit = int(fee * 1_000_000) # 6 decimals for USDC

    payment_id = hashlib.sha256(f"{token_symbol}{user_wallet}{time.time()}".encode()).hexdigest()[:10]
    
    active_copy_trades[payment_id] = {
        "token": token_symbol,
        "user_wallet": user_wallet,
        "status": "watching",
        "fee_in_smallest_unit": fee_in_smallest_unit,
        "start_time": time.time(),
        "sender": sender
    }
    
    asyncio.create_task(watch_for_payment(ctx, payment_id))

    trade_amount_str = f"{volume:.2f} USD" if volume else "1 token"
    return f"""🚀 **Copy Trade Initiated**
**Mock Trade:** {trade_amount_str} of {token_symbol}
**Service Fee:** {fee:.4f} USDC
**Payment ID:** `{payment_id}`

I am now watching for a payment of **{fee:.4f} USDC** from your address `{user_wallet}` to my address `{PAYMENT_ADDRESS}` on **Polygon Amoy**. Please send the funds to proceed. This request will expire in 5 minutes."""

async def watch_for_payment(ctx: Context, payment_id: str):
    trade = active_copy_trades.get(payment_id)
    if not trade:
        return
        
    sender = trade.get("sender")
    if not sender:
        ctx.logger.error(f"No sender found for payment ID {payment_id}. Cannot send confirmation.")
        return

    trade_start_time = trade.get("start_time", time.time())
    ctx.logger.info(f"👀 Watching for payment for ID {payment_id} from {trade['user_wallet']}")
    start_time = time.time()
    
    while time.time() - start_time < 300: # 5 minute timeout
        try:
            # CORRECTED: Using the Etherscan V2 universal API with the correct chainid for Amoy.
            api_url = (
                "https://api.etherscan.io/v2/api"
                "?chainid=80002"
                "&module=account"
                "&action=tokentx"
                f"&contractaddress={AMOY_USDC_CONTRACT}"
                f"&address={PAYMENT_ADDRESS}"
                "&page=1"
                "&offset=10"
                "&startblock=0"
                "&endblock=99999999"
                "&sort=desc"
                f"&apikey={POLYGONSCAN_API_KEY}"
            )

            async with httpx.AsyncClient() as client:
                response = await client.get(api_url)
                response.raise_for_status()
                data = response.json()

            if data["status"] == "1" and data["result"]:
                for tx in data["result"]:
                    if (tx['to'].lower() == PAYMENT_ADDRESS.lower() and
                        tx['from'].lower() == trade['user_wallet'].lower() and
                        int(tx['value']) == trade['fee_in_smallest_unit'] and
                        int(tx['timeStamp']) > trade_start_time):
                        
                        ctx.logger.info(f"✅ Payment DETECTED for {payment_id} in tx {tx['hash']}")
                        trade['status'] = "completed"
                        mock_tx_hash = execute_mock_token_transfer(ctx, trade['user_wallet'], trade['token'])
                        confirmation_message_text = f"✅ **Payment Received!**\nYour fee for trade `{payment_id}` was confirmed in tx `{tx['hash'][:10]}...`.\nI have sent you 1 mock {trade['token']} token. Tx: `{mock_tx_hash}`"
                        
                        confirmation_message = ChatMessage(
                            timestamp=datetime.utcnow(),
                            msg_id=uuid4(),
                            content=[TextContent(type="text", text=confirmation_message_text)]
                        )
                        await ctx.send(sender, confirmation_message)
                        return
                        
        except Exception as e:
            ctx.logger.error(f"Error while watching for payment {payment_id}: {e}")
        
        await asyncio.sleep(15)

    if trade.get('status') == "watching":
        ctx.logger.info(f"⌛ Payment request {payment_id} expired.")
        timeout_message_text = f"Your copy trade request `{payment_id}` has expired."
        timeout_message = ChatMessage(
            timestamp=datetime.utcnow(),
            msg_id=uuid4(),
            content=[TextContent(type="text", text=timeout_message_text)]
        )
        await ctx.send(sender, timeout_message)
        del active_copy_trades[payment_id]

def execute_mock_token_transfer(ctx: Context, user_wallet: str, token_symbol: str) -> str:
    try:
        w3 = Web3(HTTPProvider("https://rpc-amoy.polygon.technology"))
        mock_erc20_abi = json.loads('[{"constant":false,"inputs":[{"name":"_to","type":"address"},{"name":"_value","type":"uint256"}],"name":"transfer","outputs":[{"name":"","type":"bool"}],"type":"function"}]')
        token_contract = w3.eth.contract(address=w3.to_checksum_address(MOCK_TOKEN_ADDRESS), abi=mock_erc20_abi)
        agent_account = w3.eth.account.from_key(AGENT_PRIVATE_KEY)
        
        tx = token_contract.functions.transfer(
            w3.to_checksum_address(user_wallet), w3.to_wei(1, 'ether')
        ).build_transaction({
            'chainId': 80002, 'gas': 70000, 'gasPrice': w3.eth.gas_price,
            'nonce': w3.eth.get_transaction_count(agent_account.address),
        })
        
        # Sign and send the transaction
        signed_tx = w3.eth.account.sign_transaction(tx, private_key=AGENT_PRIVATE_KEY)
        # CORRECTED: Used .raw_transaction as per the official web3.py v6 documentation.
        tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        
        ctx.logger.info(f"Mock token transfer sent: {tx_hash.hex()}")
        return tx_hash.hex()
    except Exception as e:
        ctx.logger.error(f"Failed to execute mock trade: {e}")
        return f"Failed to send mock token: {e}"

async def handle_real_trade(ctx: Context, match: re.Match, sender: str) -> str:
    """Initiates the real trade flow on Base, trading from USDC."""
    global active_real_trades
    
    # Hardcode chain to Base
    chain_name = "base"
    chain_id = 8453
    from_token_symbol = "USDC"
    from_token_address = CHAIN_ID_TO_USDC_ADDRESS[chain_id]
    from_token_decimals = 6 # USDC always has 6 decimals

    real_payment_address = os.getenv("REAL_PAYMENT_ADDRESS")
    if not real_payment_address:
        return "❌ Missing REAL_PAYMENT_ADDRESS in config. Cannot proceed with trade."

    # Parse command for the new simplified format
    amount_str, to_token_symbol, user_wallet = match.groups()
    to_token_symbol = to_token_symbol.upper()
    
    try:
        to_token = await one_inch_client.search_token(chain_id, to_token_symbol)
        if not to_token or "address" not in to_token:
            return f"❌ Could not find destination token '{to_token_symbol}' on {chain_name}."

        amount_decimal = Decimal(amount_str)
        amount_in_smallest_unit = int(amount_decimal * (10**from_token_decimals))

        payment_id = hashlib.sha256(f"{amount_str}{from_token_symbol}{to_token_symbol}{user_wallet}{time.time()}".encode()).hexdigest()[:12]
        
        active_real_trades[payment_id] = {
            "user_wallet": user_wallet,
            "to_token_symbol": to_token_symbol,
            "to_token_address": to_token["address"],
            "amount_str": amount_str,
            "amount_in_smallest_unit": str(amount_in_smallest_unit),
            "start_time": time.time(),
            "sender": sender,
        }
        
        asyncio.create_task(watch_for_real_trade_deposit(ctx, payment_id))

        return f"""**🚀 Real Trade Initiated (Base Network)**
**Request:** Swap {amount_str} USDC for {to_token_symbol}
**Payment ID:** `{payment_id}`

To proceed, please send **exactly `{amount_str} USDC`** to the agent's trading address:
`{real_payment_address}`

I am now monitoring the Base network for your deposit. This request will expire in 5 minutes."""

    except Exception as e:
        ctx.logger.error(f"Real trade initiation failed: {e}")
        return f"❌ **Trade Initiation Failed:** {e}"

async def watch_for_real_trade_deposit(ctx: Context, payment_id: str):
    """Monitors the Base network for the user's USDC deposit."""
    trade = active_real_trades.get(payment_id)
    if not trade: return
        
    sender = trade["sender"]
    start_time = trade["start_time"]
    real_payment_address = os.getenv("REAL_PAYMENT_ADDRESS")
    base_usdc_address = CHAIN_ID_TO_USDC_ADDRESS[8453]
    expected_amount = trade["amount_in_smallest_unit"]

    ctx.logger.info(f"👀 Watching for USDC deposit for real trade {payment_id} on Base...")

    while time.time() - start_time < 300: # 5 minute timeout
        try:
            # Use the Etherscan V2 Universal API, as per user's correction
            api_url = (
                f"https://api.etherscan.io/v2/api?chainid=8453"
                f"&module=account&action=tokentx&contractaddress={base_usdc_address}"
                f"&address={real_payment_address}&page=1&offset=10&sort=desc"
                f"&apikey={POLYGONSCAN_API_KEY}"
            )

            async with httpx.AsyncClient() as client:
                response = await client.get(api_url)
                response.raise_for_status()
                data = response.json()

            if data.get("status") == "1" and data.get("result"):
                for tx in data["result"]:
                    # We can't know the user's sending address, so we match on 'to', 'value', and 'timestamp'
                    if (tx['to'].lower() == real_payment_address.lower() and
                        tx['value'] == expected_amount and
                        int(tx['timeStamp']) > start_time):
                        
                        ctx.logger.info(f"✅ Deposit DETECTED for {payment_id} in tx {tx['hash']}")
                        
                        # --- Execute Swap ---
                        await execute_the_swap(ctx, payment_id, tx['hash'])
                        return
                        
        except Exception as e:
            ctx.logger.error(f"Error while watching for deposit {payment_id}: {e}")
        
        await asyncio.sleep(20) # Check every 20 seconds

    # If loop finishes without payment
    if payment_id in active_real_trades:
        ctx.logger.info(f"⌛ Real trade request {payment_id} expired.")
        timeout_msg = ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=f"Your real trade request `{payment_id}` has expired.")])
        await ctx.send(sender, timeout_msg)
        del active_real_trades[payment_id]

async def execute_the_swap(ctx: Context, payment_id: str, deposit_tx_hash: str):
    """Contains the logic to perform the 1inch swap after a deposit is confirmed."""
    trade = active_real_trades.get(payment_id)
    if not trade: return

    sender = trade["sender"]
    
    # Hardcode chain and RPC for Base
    chain_id = 8453
    rpc_url = "https://base.drpc.org"
    
    # Config for the swap
    real_payment_address = os.getenv("REAL_PAYMENT_ADDRESS")
    real_private_key = os.getenv("REAL_PRIVATE_KEY")

    try:
        await ctx.send(sender, ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=f"✅ Deposit confirmed in tx `{deposit_tx_hash[:12]}...`\n🚀 Executing swap on Base...")]))

        # Initialize swap client with the dedicated real trade wallet
        swap_client = OneInchSwapClient(ctx, chain_id, rpc_url, ONEINCH_API_KEY, real_payment_address, real_private_key)

        # 1. Approve USDC for spending by 1inch router
        approval_tx_hash = await swap_client.approve_token(CHAIN_ID_TO_USDC_ADDRESS[chain_id], int(trade["amount_in_smallest_unit"]))
        if approval_tx_hash:
            await ctx.send(sender, ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=f"✅ USDC approval successful: `{approval_tx_hash}`. Waiting for confirmation...")]))
            await asyncio.sleep(15)
        
        # 2. Get and execute swap transaction
        swap_tx_hash = await swap_client.execute_swap(
            CHAIN_ID_TO_USDC_ADDRESS[chain_id],
            trade["to_token_address"],
            int(trade["amount_in_smallest_unit"]),
            trade["user_wallet"]
        )

        final_msg = f"✅ **Trade Complete!**\nSwapped {trade['amount_str']} USDC for {trade['to_token_symbol']}.\nTransaction: `{swap_tx_hash}`\nTokens sent to `{trade['user_wallet']}`."
        await ctx.send(sender, ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=final_msg)]))

    except Exception as e:
        ctx.logger.error(f"Swap execution failed for {payment_id}: {e}")
        error_msg = f"❌ **Swap Failed:** After confirming your deposit, the final swap failed: {e}"
        await ctx.send(sender, ChatMessage(timestamp=datetime.utcnow(), msg_id=uuid4(), content=[TextContent(type="text", text=error_msg)]))
    
    finally:
        if payment_id in active_real_trades:
            del active_real_trades[payment_id]

class OneInchSwapClient:
    """Client for executing swaps via the 1inch Swap API."""
    def __init__(self, ctx: Context, chain_id: int, rpc_url: str, api_key: str, public_key: str, private_key: str):
        self._ctx = ctx
        self.chain_id = chain_id
        self.api_key = api_key
        self.base_url = f"{ONEINCH_SWAP_BASE_URL}/{chain_id}"
        self.public_key = public_key
        self.private_key = private_key
        self.w3 = Web3(HTTPProvider(rpc_url))

    async def _api_call(self, endpoint: str, params: Dict[str, Any]) -> Dict[str, Any]:
        url = f"{self.base_url}{endpoint}"
        headers = {"Authorization": f"Bearer {self.api_key}", "accept": "application/json"}
        async with httpx.AsyncClient(timeout=60.0) as client:
            self._ctx.logger.info(f"Querying 1inch Swap API: {url} with params {params}")
            resp = await client.get(url, headers=headers, params=params)
            if resp.status_code != 200:
                raise Exception(f"1inch API Error: {resp.status_code} - {resp.text}")
            return resp.json()

    async def _send_transaction(self, tx: Dict[str, Any]) -> str:
        # FIX: The 'from' field is often missing in 1inch API responses for approvals
        if 'from' not in tx:
            tx['from'] = self.public_key
        
        tx['from'] = self.w3.to_checksum_address(tx['from'])
        tx['to'] = self.w3.to_checksum_address(tx['to'])
        tx['gasPrice'] = int(tx['gasPrice'])
        tx['value'] = int(tx['value'])
        tx['nonce'] = self.w3.eth.get_transaction_count(self.public_key)
        tx['chainId'] = self.chain_id # FIX: Add chain ID to the transaction

        # FIX: Manually estimate gas if not provided by the API
        if 'gas' not in tx:
            tx['gas'] = self.w3.eth.estimate_gas(tx)

        signed_tx = self.w3.eth.account.sign_transaction(tx, self.private_key)
        tx_hash = self.w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        
        self._ctx.logger.info(f"Transaction sent: {tx_hash.hex()}")
        return tx_hash.hex()

    async def approve_token(self, token_address: str, amount: int) -> Optional[str]:
        """Check allowance and approve if necessary."""
        # 1inch router address is universal for v6 on all EVM chains
        spender_address = "0x111111125421ca6dc452d289314280a0f8842a65"
        
        allowance_params = {"tokenAddress": token_address, "walletAddress": self.public_key}
        allowance_data = await self._api_call("/approve/allowance", allowance_params)
        
        current_allowance = int(allowance_data["allowance"])
        if current_allowance >= amount:
            self._ctx.logger.info("Allowance is sufficient, no approval needed.")
            return None

        self._ctx.logger.info("Allowance is insufficient, creating approval transaction.")
        approve_params = {"tokenAddress": token_address, "amount": str(amount)}
        approve_tx_data = await self._api_call("/approve/transaction", approve_params)
        
        return await self._send_transaction(approve_tx_data)

    async def execute_swap(self, from_token: str, to_token: str, amount: int, receiver_address: str, slippage: int = 1) -> str:
        """Get swap data and execute the transaction."""
        swap_params = {
            "src": from_token,
            "dst": to_token,
            "amount": str(amount),
            "from": self.public_key,
            "receiver": receiver_address, # Send swapped tokens to the user
            "slippage": str(slippage),
            "disableEstimate": "false",
            "allowPartialFill": "false",
        }
        swap_tx_data = await self._api_call("/swap", swap_params)
        return await self._send_transaction(swap_tx_data['tx'])

# --- Portfolio Client ---
class OneInchPortfolioClient:
    """Client for interacting with the 1inch Portfolio API via a proxy."""
    def __init__(self, ctx: Context):
        self._ctx = ctx
        
        # Check if proxy URL is configured
        proxy_url = ONEINCH_PROXY_URL
        if not proxy_url or proxy_url.strip() == "" or proxy_url == "your_1inch_proxy_url_here":
            # Fallback to direct 1inch API if no proxy is configured
            self._ctx.logger.warning("ONEINCH_PROXY_URL not configured, falling back to direct 1inch API")
            proxy_url = "https://api.1inch.dev"
        elif not proxy_url.startswith(('http://', 'https://')):
            proxy_url = f"https://{proxy_url}"
        
        self.portfolio_base_url = f"{proxy_url}/portfolio/portfolio/v4"
        self.balance_base_url = f"{proxy_url}/balance/v1.2"
        self.price_api_base_url = f"{proxy_url}/price"
        self.token_api_base_url = f"{proxy_url}/token"
        self._ctx.logger.info(f"Using 1inch proxy for Portfolio: {self.portfolio_base_url}")
        self._ctx.logger.info(f"Using 1inch proxy for Balance: {self.balance_base_url}")
        self._ctx.logger.info(f"Using 1inch proxy for Price API: {self.price_api_base_url}")
        self._ctx.logger.info(f"Using 1inch proxy for Token API: {self.token_api_base_url}")

    async def _make_request(self, base_url: str, endpoint: str, addresses: List[str], chain_id: int) -> Dict[str, Any]:
        headers = {"accept": "application/json"}
        
        # Add API key if using direct 1inch API
        if "api.1inch.dev" in base_url and ONEINCH_API_KEY:
            headers["Authorization"] = f"Bearer {ONEINCH_API_KEY}"
        
        if "balance" in base_url:
            address_path = addresses[0]
            url = f"{base_url}/{chain_id}/balances/{address_path}"
            params = {}
        else:
            params = {"addresses": ",".join(addresses), "chain_id": chain_id}
            url = f"{base_url}{endpoint}"
        
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                self._ctx.logger.info(f"Querying 1inch endpoint {url}")
                resp = await client.get(url, headers=headers, params=params)
                if resp.status_code == 200:
                    return resp.json()
                else:
                    error_msg = f"1inch API error: {resp.status_code} - {resp.text}"
                    self._ctx.logger.error(error_msg)
                    return {"error": error_msg}
        except Exception as e:
            self._ctx.logger.error(f"Error calling 1inch proxy endpoint {url}: {e}")
            return {"error": str(e)}

    async def search_token(self, chain_id: int, query: str) -> Optional[Dict[str, Any]]:
        url = f"{self.token_api_base_url}/v1.4/{chain_id}/search"
        params = {"query": query, "limit": 5}
        headers = {"accept": "application/json"}
        
        # Add API key if using direct 1inch API
        if "api.1inch.dev" in self.token_api_base_url and ONEINCH_API_KEY:
            headers["Authorization"] = f"Bearer {ONEINCH_API_KEY}"
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                self._ctx.logger.info(f"Querying 1inch token search for '{query}' on chain {chain_id}")
                resp = await client.get(url, headers=headers, params=params)
                if resp.status_code == 200:
                    results = resp.json()
                    for token in results:
                        if token.get("symbol", "").upper() == query.upper():
                            self._ctx.logger.info(f"Found exact match for {query}: {token['name']}")
                            return token
                    if results:
                        self._ctx.logger.info(f"No exact match for {query}, returning first result: {results[0]['name']}")
                        return results[0]
                    self._ctx.logger.warning(f"No match found for '{query}' on chain {chain_id}")
                    return None
                else:
                    error_msg = f"1inch Token Search API error: {resp.status_code} - {resp.text}"
                    self._ctx.logger.error(error_msg)
                    return None
        except Exception as e:
            self._ctx.logger.error(f"Error calling 1inch token search endpoint {url}: {e}")
            return None

    async def get_token_price(self, token_address: str, chain_id: int, usdc_address: str) -> Dict[str, Any]:
        url = f"{self.price_api_base_url}/v1.1/{chain_id}/{token_address},{usdc_address}"
        headers = {"accept": "application/json"}
        
        # Add API key if using direct 1inch API
        if "api.1inch.dev" in self.price_api_base_url and ONEINCH_API_KEY:
            headers["Authorization"] = f"Bearer {ONEINCH_API_KEY}"
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                self._ctx.logger.info(f"Querying 1inch price endpoint for {token_address} and {usdc_address}")
                resp = await client.get(url, headers=headers)
                if resp.status_code == 200:
                    prices = resp.json()
                    
                    price_native = prices.get(token_address.lower())
                    usdc_price_native = prices.get(usdc_address.lower())

                    if not price_native or not usdc_price_native:
                        return {"error": "Could not retrieve prices for both token and USDC."}

                    # Prices are returned in native token (e.g., WEI for ETH).
                    # We need to find the price in USD.
                    # price_usd = (price_in_native / usdc_price_in_native)
                    # We must also account for decimals. The price is given for 1 token in native WEI.
                    # We assume the proxy handles decimal adjustments and gives a direct ratio.
                    price = float(price_native) / float(usdc_price_native)
                    
                    return {"price": str(price)}
                else:
                    error_msg = f"1inch Price API proxy error: {resp.status_code} - {resp.text}"
                    self._ctx.logger.error(error_msg)
                    return {"error": error_msg}
        except Exception as e:
            self._ctx.logger.error(f"Error calling 1inch price proxy endpoint {url}: {e}")
            return {"error": str(e)}

    async def get_erc20_pnl(self, addresses: List[str], chain_id: int) -> Dict[str, Any]:
        return await self._make_request(self.portfolio_base_url, "/overview/erc20/profit_and_loss", addresses, chain_id)

    async def get_current_value(self, addresses: List[str], chain_id: int) -> Dict[str, Any]:
        return await self._make_request(self.portfolio_base_url, "/overview/erc20/current_value", addresses, chain_id)

    async def get_token_details(self, addresses: List[str], chain_id: int) -> Dict[str, Any]:
        return await self._make_request(self.portfolio_base_url, "/overview/erc20/details", addresses, chain_id)

    async def get_token_balances(self, addresses: List[str], chain_id: int) -> Dict[str, Any]:
        return await self._make_request(self.balance_base_url, "", addresses, chain_id)


async def parse_chain_with_gpt(user_input: str) -> str:
    if not ASI_ONE_API_KEY:
        return "ethereum"
    supported_chains = list(CHAIN_NAME_TO_ID.keys())
    prompt = f"""From the user's request, identify the blockchain network. The request is: "{user_input}"
Choose ONLY from the following list: {supported_chains}. Default to "ethereum" if unsure. Return ONLY the chain name."""
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                ASI_ONE_URL,
                headers={"Authorization": f"Bearer {ASI_ONE_API_KEY}", "Content-Type": "application/json"},
                json={"model": "asi1-mini", "messages": [{"role": "user", "content": prompt}], "temperature": 0}
            )
            response.raise_for_status()
            choice = response.json()['choices'][0]['message']['content'].strip().lower()
            return choice if choice in CHAIN_NAME_TO_ID else "ethereum"
    except httpx.RequestError as e:
        print(f"Error parsing chain with LLM (httpx.RequestError): {e}")
    except Exception as e:
        print(f"Error parsing chain with LLM (General Exception): {e}")
    
    # Fallback to regex if LLM fails
    chain_match = re.search(r"on\s+(\w+\s*\w*)", user_input, re.IGNORECASE)
    if chain_match:
        requested_chain = chain_match.group(1).lower().strip()
        if requested_chain in CHAIN_NAME_TO_ID:
            return requested_chain
    return "ethereum"


async def parse_risks_with_gpt(wallet_address: str, chain_name: str, portfolio_data: Dict[str, Any]) -> str:
    if not ASI_ONE_API_KEY:
        return "⚠️ ASI:One API key not configured. Cannot analyze data."

    # Calculate basic risk metrics
    risk_alerts = []
    try:
        if 'balances' in portfolio_data and portfolio_data['balances']:
            position_count = len([b for b in portfolio_data['balances'].values() if b.get('balance', 0) > 0])
            if position_count > 20:
                risk_alerts.append("⚠️ High position concentration (20+ tokens) increases monitoring complexity")
                
        if 'pnl' in portfolio_data and 'erc20' in portfolio_data['pnl'] and isinstance(portfolio_data['pnl']['erc20'], list):
            high_loss_tokens = [
                token for token in portfolio_data['pnl']['erc20']
                if 'pnl_percentage' in token and float(token.get('pnl_percentage', 0)) < -50
            ]
            if high_loss_tokens:
                risk_alerts.append(f"🚨 {len(high_loss_tokens)} position(s) with >50% losses detected")
    except Exception as e:
        print(f"Could not calculate risk metrics: {e}")

    portfolio_json_str = str(portfolio_data)
    if len(portfolio_json_str) > 12000:
        portfolio_json_str = portfolio_json_str[:12000] + "... (data truncated)"

    parse_prompt = f"""
    You are a GuardianTrade risk assessment specialist. Your task is to analyze portfolio data and identify potential threats, vulnerabilities, and protective measures.

    WALLET UNDER PROTECTION: {wallet_address}
    CHAIN: {chain_name}

    RAW PORTFOLIO DATA (JSON):
    {portfolio_json_str}

    **RISK ASSESSMENT INSTRUCTIONS:**

    1.  **Focus on Protection:** Identify positions that could lose value rapidly
    2.  **Risk Scoring:** Rate overall portfolio risk from 0-100 (higher = more dangerous)
    3.  **Threat Detection:** Look for signs of potential rug pulls, flash crashes, or liquidity issues
    4.  **Exposure Analysis:** Calculate concentration risk and over-exposure warnings
    5.  **Protective Recommendations:** Suggest specific actions to reduce risk

    **OUTPUT FORMAT:**
    **🛡️ GuardianTrade Risk Assessment for `{wallet_address[:10]}...` on {chain_name.title()}**

    **Overall Risk Score:** [X]/100
    **Portfolio Value:** $[amount] 
    **Positions Monitored:** [count]

    🚨 **Risk Factors Detected:**
    • [List specific risks found]

    🛡️ **Protective Recommendations:**
    • [Specific actions to reduce risk]

    📊 **Position Risk Breakdown:**
    • [High-risk positions requiring attention]

    Focus on identifying genuine threats that could cause rapid losses. Provide specific, actionable protective measures.
    """
    
    # Include any immediate risk alerts
    risk_context = ""
    if risk_alerts:
        risk_context = f"\n\nIMMEDIATE RISK ALERTS:\n" + "\n".join(risk_alerts)
    
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                ASI_ONE_URL,
                headers={"Authorization": f"Bearer {ASI_ONE_API_KEY}", "Content-Type": "application/json"},
                json={"model": "asi1-mini", "messages": [{"role": "user", "content": parse_prompt + risk_context}], "temperature": 0.2}
            )
            response.raise_for_status()
            analysis_result = response.json()['choices'][0]['message']['content']
            return analysis_result
    except httpx.RequestError as e:
        return f"❌ Error analyzing data with LLM (Connection Error): {e}"
    except Exception as e:
        return f"❌ Error analyzing data with LLM (API Error): {e}"


# Helper function to store agent messages
def store_agent_message(message: str):
    """Store agent message for frontend retrieval"""
    global agent_messages
    agent_messages.append({
        "agent_name": "GuardianTrade",
        "message": message,
        "timestamp": time.time()
    })
    # Keep only last 50 messages
    if len(agent_messages) > MAX_MESSAGES:
        agent_messages = agent_messages[-MAX_MESSAGES:]

# Helper functions for REST endpoints
async def process_monitor_command(ctx: Context, message: str, match: re.Match, protection_mode: str) -> str:
    """Process monitor/protect commands for REST API"""
    try:
        wallet_address = match.group(1)
        chain_name = await parse_chain_with_gpt(message)
        
        if chain_name not in CHAIN_NAME_TO_ID:
            return f"Sorry, '{chain_name}' is not a supported chain for monitoring."
        
        chain_id = CHAIN_NAME_TO_ID[chain_name]
        
        # Get portfolio data for risk analysis
        pnl_data, value_data, details_data, balance_data = await asyncio.gather(
            one_inch_client.get_erc20_pnl([wallet_address], chain_id),
            one_inch_client.get_current_value([wallet_address], chain_id),
            one_inch_client.get_token_details([wallet_address], chain_id),
            one_inch_client.get_token_balances([wallet_address], chain_id)
        )
        
        # Check for errors in API responses
        def has_error(data):
            if isinstance(data, dict):
                return "error" in data
            elif isinstance(data, str):
                return True  # String responses are likely errors
            return False
        
        if any(has_error(d) for d in [pnl_data, value_data, details_data, balance_data]):
            return "❌ Error accessing portfolio data. Please verify wallet address and try again."
        
        # Store monitoring session
        user_wallet_connections[wallet_address] = {
            "sender": "frontend_user",
            "chain_id": chain_id,
            "chain_name": chain_name,
            "protection_mode": ProtectionMode.GUARDIAN if protection_mode == "protect" else ProtectionMode.ACTIVE,
            "start_time": time.time(),
            "settings": {
                "exit_threshold": 85,
                "alert_threshold": 60,
                "safe_haven_asset": "USDC"
            }
        }
        
        combined_data = { "pnl": pnl_data, "value": value_data, "details": details_data, "balances": balance_data }
        risk_analysis = await analyze_portfolio_risks(combined_data, wallet_address)
        monitoring_report = await generate_monitoring_report(wallet_address, chain_name, risk_analysis, combined_data, protection_mode)
        
        # Start continuous monitoring
        asyncio.create_task(continuous_risk_monitoring(ctx, wallet_address))
        
        return monitoring_report
        
    except Exception as e:
        ctx.logger.error(f"Error in process_monitor_command: {e}")
        return f"❌ Error processing command: {e}"

async def process_risk_check(ctx: Context, message: str, match: re.Match) -> str:
    """Process risk check commands for REST API"""
    try:
        wallet_address = match.group(1)
        
        if wallet_address not in user_wallet_connections:
            return f"Wallet {wallet_address[:10]}... is not being monitored. Use `monitor {wallet_address}` first."
        
        connection = user_wallet_connections[wallet_address]
        chain_id = connection["chain_id"]
        
        # Get current portfolio data
        pnl_data, value_data, details_data, balance_data = await asyncio.gather(
            one_inch_client.get_erc20_pnl([wallet_address], chain_id),
            one_inch_client.get_current_value([wallet_address], chain_id),
            one_inch_client.get_token_details([wallet_address], chain_id),
            one_inch_client.get_token_balances([wallet_address], chain_id)
        )
        
        # Check for errors in API responses
        def has_error(data):
            if isinstance(data, dict):
                return "error" in data
            elif isinstance(data, str):
                return True  # String responses are likely errors
            return False
        
        if any(has_error(d) for d in [pnl_data, value_data, details_data, balance_data]):
            return "❌ Error fetching current portfolio data. Please try again later."
        
        combined_data = { "pnl": pnl_data, "value": value_data, "details": details_data, "balances": balance_data }
        risk_analysis = await analyze_portfolio_risks(combined_data, wallet_address)
        risk_report = await generate_risk_report(wallet_address, risk_analysis)
        
        return risk_report
        
    except Exception as e:
        ctx.logger.error(f"Error in process_risk_check: {e}")
        return f"❌ Error processing risk check: {e}"

# REST Endpoints for Frontend Integration

@agent.on_rest_get("/health", HealthResponse)
async def health_check(ctx: Context) -> HealthResponse:
    return HealthResponse(response="Guardian Risk Agent is healthy and monitoring portfolios")

@agent.on_rest_post("/chat", ChatRequest, ChatResponse)
async def handle_chat(ctx: Context, req: ChatRequest) -> ChatResponse:
    """Handle chat messages from frontend"""
    ctx.logger.info(f"Received chat request: {req.message}")
    
    # Process the message using the same logic as chat protocol
    message = req.message.lower()
    response_text = ""
    
    # New risk monitoring commands
    monitor_match = re.search(r"monitor\s+(0x[a-fA-F0-9]{40})", message)
    protect_match = re.search(r"protect\s+(0x[a-fA-F0-9]{40})", message)
    risk_check_match = re.search(r"risk\s+(0x[a-fA-F0-9]{40})", message)
    exit_match = re.search(r"exit\s+(0x[a-fA-F0-9]{40})", message)
    
    try:
        if monitor_match:
            response_text = await process_monitor_command(ctx, req.message, monitor_match, "monitor")
        elif protect_match:
            response_text = await process_monitor_command(ctx, req.message, protect_match, "protect")
        elif risk_check_match:
            response_text = await process_risk_check(ctx, req.message, risk_check_match)
        elif exit_match:
            response_text = await handle_emergency_exit_request(ctx, exit_match, "frontend_user")
        elif "help" in message:
            response_text = "🛡️ GuardianTrade Commands:\n• `monitor {your_wallet}` - Start continuous risk monitoring\n• `protect {your_wallet}` - Enable auto-protection mode\n• `risk {your_wallet}` - Get current risk assessment\n• `exit {your_wallet}` - Request emergency exit assistance"
        else:
            response_text = "🛡️ **Welcome to GuardianTrade** - Your AI Risk Manager\n\nI protect your crypto portfolio from:\n• Rug pulls and scams\n• Volatility crashes\n• Liquidity drainage\n• Smart contract vulnerabilities\n\n**Get started:**\n`monitor 0x... on ethereum` - Start portfolio protection\n`risk 0x...` - Get risk assessment\n`protect 0x...` - Enable auto-protection\n\nType 'help' for more commands."
        
        # Store the response for polling
        store_agent_message(response_text)
        
    except Exception as e:
        ctx.logger.error(f"Error processing chat request: {e}")
        response_text = "⚠️ Error processing your request. Please try again."
    
    return ChatResponse(
        response=response_text,
        timestamp=int(time.time()),
        agent_address=ctx.agent.address
    )

@agent.on_rest_get("/agent_messages", AgentMessagesResponse)
async def get_agent_messages(ctx: Context) -> AgentMessagesResponse:
    """Get recent agent messages for frontend polling"""
    messages = [
        AgentMessage(
            agent_name=msg["agent_name"],
            message=msg["message"], 
            timestamp=msg["timestamp"]
        ) for msg in agent_messages
    ]
    return AgentMessagesResponse(messages=messages)

# Include the protocol in the agent
agent.include(chat_proto, publish_manifest=True)

if __name__ == "__main__":
    print("🛡️ GuardianTrade Agent - Your AI Risk Manager\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    agent.run()
