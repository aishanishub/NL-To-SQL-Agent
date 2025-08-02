//components/ChatWindow.jsx
import React, { useState, useRef, useEffect } from 'react';
import Message from './Message';

export default function ChatWindow({ messages, onSend }) {
  const [input, setInput] = useState('');
  const bottomRef = useRef();

  const handleKey = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      send();
    }
  };

  const send = () => {
    if (!input.trim()) return;
    onSend(input.trim());
    setInput('');
  };

  useEffect(() => bottomRef.current?.scrollIntoView({ behavior: 'smooth' }), [messages]);

  return (
    <div className="flex flex-col flex-1 bg-white">
      <div className="flex-1 overflow-y-auto p-4 space-y-2">
        {messages.map((m, i) => <Message key={i} role={m.role} text={m.text} />)}
        <div ref={bottomRef} />
      </div>
      <div className="p-4 bg-gray-100 flex space-x-2 border-t">
        <textarea
          rows="1"
          className="flex-1 border rounded p-2 resize-none text-black focus:outline-none focus:ring-1 focus:ring-blue-500"
          placeholder="Type your question..."
          value={input}
          onChange={e => setInput(e.target.value)}
          onKeyDown={handleKey}
        />
        <button onClick={send} className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-500">
          Send
        </button>
      </div>
    </div>
  );
}