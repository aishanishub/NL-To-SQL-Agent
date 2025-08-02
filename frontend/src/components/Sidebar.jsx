//components/Sidebar.jsx
import React from 'react';

export default function Sidebar({ conversations, onSelect }) {
  return (
    <div className="w-64 bg-white border-r p-4 overflow-y-auto h-screen flex flex-col text-gray-800">
      <h2 className="text-lg font-semibold mb-4 text-gray-900">Previous Chats</h2>
      {conversations.map((chat, idx) => (
        <button
          key={idx}
          onClick={() => onSelect(idx)}
          className="mb-3 text-left p-2 border rounded bg-gray-50 hover:bg-blue-100 transition text-sm text-gray-800"
        >
          {chat[0]?.text.slice(0, 60) || "Untitled"}
        </button>
      ))}
    </div>
  );
}
