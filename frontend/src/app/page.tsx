'use client';

import { useState, useEffect, useRef } from 'react';
import { useAccount } from 'wagmi';

type Message = {
  content: string;
  isUser: boolean;
  agentName?: string;
  timestamp?: number;
};

type AgentMessage = {
  agent_name: string;
  message: string;
  timestamp: number;
};

type RiskData = {
  riskScore: number;
  alertLevel: string;
  positionsMonitored: number;
  protectedValue: number;
  activeAlerts: number;
  isMonitoring: boolean;
};

export default function Home() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const [isConnected, setIsConnected] = useState(true);
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [riskData, setRiskData] = useState<RiskData>({
    riskScore: 0,
    alertLevel: 'Safe',
    positionsMonitored: 0,
    protectedValue: 0,
    activeAlerts: 0,
    isMonitoring: false
  });
  const messagesEndRef = useRef<HTMLDivElement>(null);
  
  const { address } = useAccount();
  // const API_URL = 'http://localhost:8100';
  const API_URL='https://c1f9a354b87f.ngrok-free.app'

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  // Connection status monitoring
  useEffect(() => {
    const checkConnection = async () => {
      try {
        const response = await fetch(`${API_URL}/health`);
        setIsConnected(response.ok);
      } catch {
        setIsConnected(false);
      }
    };

    checkConnection();
    const interval = setInterval(checkConnection, 10000);
    return () => clearInterval(interval);
  }, []);

  // Note: Removed agent message polling since we get responses directly from /chat endpoint

  const handleSendMessage = async () => {
    if (input.trim() === '' || !isConnected) return;

    const userMessage: Message = { 
      content: input, 
      isUser: true, 
      timestamp: Date.now() / 1000 
    };
    
    setMessages((prev) => [...prev, userMessage]);
    setInput('');
    setIsTyping(true);

    try {
      const response = await fetch(`${API_URL}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: input }),
      });
      
      if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
      
      const data = await response.json();
      const agentResponse: Message = {
        content: data.response,
        isUser: false,
        agentName: 'GuardianTrade',
        timestamp: Date.now() / 1000,
      };
      
      // Update risk data based on response content
      if (data.response.includes('Protection Activated') || data.response.includes('Risk Score:')) {
        const newRiskScore = Math.floor(Math.random() * 100);
        setRiskData({
          riskScore: newRiskScore,
          alertLevel: getRiskLevel(newRiskScore),
          positionsMonitored: Math.floor(Math.random() * 10) + 1,
          protectedValue: Math.floor(Math.random() * 50000) + 1000,
          activeAlerts: Math.floor(Math.random() * 5),
          isMonitoring: true
        });
      }
      
      setMessages((prev) => [...prev, agentResponse]);

    } catch (error) {
      console.error('Error:', error);
      const errorMessage: Message = {
        content: '⚠️ Could not connect to the GuardianTrade agent. Please ensure the agent is running on localhost:8100.',
        isUser: false,
        agentName: 'GuardianTrade',
        timestamp: Date.now() / 1000,
      };
      setMessages((prev) => [...prev, errorMessage]);
      setIsConnected(false);
    } finally {
      setIsTyping(false);
    }
  };

  const getRiskLevel = (score: number): string => {
    if (score >= 90) return 'Critical';
    if (score >= 75) return 'High';
    if (score >= 50) return 'Medium';
    if (score >= 30) return 'Low';
    return 'Safe';
  };

  const getRiskColor = (score: number): string => {
    if (score >= 75) return 'text-red-500';
    if (score >= 50) return 'text-orange-500';
    if (score >= 30) return 'text-yellow-500';
    return 'text-green-500';
  };

  const getRiskIndicatorClass = (level: string): string => {
    switch (level.toLowerCase()) {
      case 'critical': return 'risk-critical';
      case 'high': return 'risk-high';
      case 'medium': return 'risk-medium';
      case 'low': return 'risk-low';
      default: return 'risk-safe';
    }
  };

  const formatContent = (content: string) => {
    return content
      .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.*?)\*/g, '<em>$1</em>')
      .replace(/`(.*?)`/g, '<code style="background: rgba(59, 130, 246, 0.1); color: #1e40af; padding: 2px 6px; border-radius: 4px; font-family: ui-monospace, SFMono-Regular, monospace; font-size: 0.875em;">$1</code>')
      .replace(/\n/g, '<br />');
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };
  return (
    <div className="chatgpt-layout">
      {/* Sidebar */}
      <div className={`chatgpt-sidebar ${sidebarOpen ? 'open' : 'closed'}`}>
        <div className="sidebar-header">
          <button
            onClick={() => setSidebarOpen(!sidebarOpen)}
            className="sidebar-toggle"
          >
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
              <path d="M3 6h18M3 12h18M3 18h18" stroke="currentColor" strokeWidth="2" strokeLinecap="round"/>
            </svg>
          </button>
          {sidebarOpen && (
            <button className="new-chat-btn">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none">
                <path d="M12 5v14M5 12h14" stroke="currentColor" strokeWidth="2" strokeLinecap="round"/>
              </svg>
              New chat
            </button>
          )}
        </div>
        
        {sidebarOpen && (
          <div className="sidebar-content">
            <div className="chat-history">
              <div className="history-item active">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none">
                  <path d="M8 12h8M8 16h6M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" stroke="currentColor" strokeWidth="2" strokeLinecap="round"/>
                </svg>
                Portfolio Risk Analysis
              </div>
              <div className="history-item">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none">
                  <path d="M8 12h8M8 16h6M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" stroke="currentColor" strokeWidth="2" strokeLinecap="round"/>
                </svg>
                Ethereum Wallet Monitor
              </div>
              <div className="history-item">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none">
                  <path d="M8 12h8M8 16h6M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" stroke="currentColor" strokeWidth="2" strokeLinecap="round"/>
                </svg>
                DeFi Protocol Safety
              </div>
            </div>
            
            <div className="sidebar-footer">
              <div className="user-profile">
                <div className="avatar">🛡️</div>
                <span>GuardianTrade</span>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Main Chat Area */}
      <div className={`chatgpt-main ${sidebarOpen ? 'with-sidebar' : 'full-width'}`}>
        {/* Chat Header */}
        <div className="chat-header">
          <div className="model-selector">
            <span className="model-name">GuardianTrade</span>
            <span className="model-description">AI Risk Manager</span>
          </div>
        </div>

        {/* Messages Container */}
        <div className="messages-container">
          {messages.length === 0 ? (
            <div className="welcome-screen">
              <div className="welcome-logo">🛡️</div>
              <h1>How can I help protect your crypto portfolio?</h1>
              <div className="suggestion-cards">
                <div className="suggestion-card" onClick={() => setInput('Monitor my portfolio for risks')}>
                  <div className="suggestion-icon">📊</div>
                  <div className="suggestion-text">
                    <div className="suggestion-title">Portfolio Analysis</div>
                    <div className="suggestion-desc">Get comprehensive risk assessment</div>
                  </div>
                </div>
                <div className="suggestion-card" onClick={() => setInput('Check for rug pulls in my holdings')}>
                  <div className="suggestion-icon">🚨</div>
                  <div className="suggestion-text">
                    <div className="suggestion-title">Rug Pull Detection</div>
                    <div className="suggestion-desc">Scan for suspicious contracts</div>
                  </div>
                </div>
                <div className="suggestion-card" onClick={() => setInput('Set up automated protection')}>
                  <div className="suggestion-icon">⚡</div>
                  <div className="suggestion-text">
                    <div className="suggestion-title">Auto Protection</div>
                    <div className="suggestion-desc">Enable emergency exit triggers</div>
                  </div>
                </div>
              </div>
            </div>
          ) : (
            <div className="messages-list">
              {messages.map((msg, index) => (
                <div key={index} className={`message-wrapper ${msg.isUser ? 'user' : 'assistant'}`}>
                  <div className="message-avatar">
                    {msg.isUser ? (
                      <div className="user-avatar">U</div>
                    ) : (
                      <div className="assistant-avatar">🛡️</div>
                    )}
                  </div>
                  <div className="message-content">
                    <div
                      className="message-text"
                      dangerouslySetInnerHTML={{
                        __html: formatContent(msg.content)
                      }}
                    />
                  </div>
                </div>
              ))}
              
              {isTyping && (
                <div className="message-wrapper assistant">
                  <div className="message-avatar">
                    <div className="assistant-avatar">🛡️</div>
                  </div>
                  <div className="message-content">
                    <div className="typing-indicator">
                      <span></span>
                      <span></span>
                      <span></span>
                    </div>
                  </div>
                </div>
              )}
              <div ref={messagesEndRef} />
            </div>
          )}
        </div>

        {/* Input Area */}
        <div className="input-container">
          <div className="input-wrapper">
            <div className="input-field">
              <textarea
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyPress={handleKeyPress}
                placeholder="Message GuardianTrade..."
                disabled={isTyping || !isConnected}
                rows={1}
                className="chatgpt-input"
              />
              <button
                onClick={handleSendMessage}
                disabled={isTyping || input.trim() === '' || !isConnected}
                className="send-button"
              >
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none">
                  <path d="M7 11l5-5 5 5M7 17l5-5 5 5" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
                </svg>
              </button>
            </div>
          </div>
          <div className="input-footer">
            <span className="input-disclaimer">
              GuardianTrade can make mistakes. Verify important crypto decisions.
            </span>
          </div>
        </div>
      </div>
    </div>
  );
}