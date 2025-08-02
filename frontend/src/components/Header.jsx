//components/Header.jsx
import React from 'react';
import { FaBars, FaPlus, FaUserCircle } from 'react-icons/fa';

export default function Header({ onToggle, onNewChat }) {
  return (
    <div className="flex items-center justify-between px-4 py-2 bg-blue-600 text-white">
      <div className="flex items-center space-x-2">
        <button onClick={onToggle}><FaBars /></button>
        <span className="text-xl font-semibold">NL - SQL Agent</span>
      </div>
      <div className="flex items-center space-x-4">
        <button
          onClick={onNewChat}
          className="flex items-center space-x-1 hover:bg-blue-500 px-2 py-1 rounded"
        >
          <FaPlus /> <span>New Chat</span>
        </button>
        <FaUserCircle size={24} />
      </div>
    </div>
  );
}