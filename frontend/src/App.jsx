//App.jsx
import React, { useState } from 'react';
import axios from 'axios';
import Header from './components/Header';
import Sidebar from './components/Sidebar';
import ChatWindow from './components/ChatWindow';

export default function App() {
  const [conversations, setConversations] = useState([]);
  const [messages, setMessages] = useState([]);
  const [showSidebar, setShowSidebar] = useState(false);

  const sendMessage = async (text) => {
    const userMsg = { role: 'user', text };
    setMessages(prev => [...prev, userMsg]);

    try {
      const res = await axios.post('http://localhost:8000/chat', { query: text });
      const newMessages = res.data.map(msg => ({ role: msg.role, text: msg.content }));
      setMessages(prev => [...prev, ...newMessages]);
    } catch {
      setMessages(prev => [...prev, { role: 'system', text: '❌ Error connecting to backend.' }]);
    }
  };

  const handleNewChat = () => {
    if (messages.length > 0) {
      setConversations(prev => [...prev, messages]);
    }
    setMessages([]);
  };

  const handleSelectChat = (index) => {
    setMessages(conversations[index]);
  };

  return (
    <div className="flex h-screen bg-gray-900 text-white">
      {showSidebar && <Sidebar conversations={conversations} onSelect={handleSelectChat} />}
      <div className="flex-1 flex flex-col">
        <Header onToggle={() => setShowSidebar(!showSidebar)} onNewChat={handleNewChat} />
        <ChatWindow messages={messages} onSend={sendMessage} />
      </div>
    </div>
  );
}