// components/Message.jsx
import React from 'react';
import { User, Bot } from 'lucide-react';

export default function Message({ role, text }) {
  const isUser = role === 'user';

  const renderFormattedText = (text) => {
    return text.split('\n').map((line, idx) => {
      if (line.startsWith('Answer:')) {
        return <div key={idx}><strong>Answer:</strong> {line.replace(/^Answer:\s*/, '')}</div>;
      }
      if (line.startsWith('Generated SQL:')) {
        return <div key={idx}><strong>Generated SQL:</strong> {line.replace(/^Generated SQL:\s*/, '')}</div>;
      }
      if (line.startsWith('Executing SQL on DuckDB:')) {
        return <div key={idx}><strong>Executing SQL on DuckDB:</strong> {line.replace(/^Executing SQL on DuckDB:\s*/, '')}</div>;
      }
      return <div key={idx}>{line}</div>;
    });
  };

  return (
    <div className={`flex items-start ${isUser ? 'justify-end' : 'justify-start'}`}>
      {!isUser && <Bot className="mr-2 mt-1 text-gray-600" size={20} />}
      <div className={`max-w-[70%] p-3 rounded-lg whitespace-pre-wrap ${isUser ? 'bg-blue-100 text-black' : 'bg-gray-200 text-black'}`}>
        {renderFormattedText(text)}
      </div>
      {isUser && <User className="ml-2 mt-1 text-gray-600" size={20} />}
    </div>
  );
}
