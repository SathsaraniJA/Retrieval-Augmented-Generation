import './ChatWindow.css'

function ChatWindow({ messages, messageEndRef }) {
  return (
    <div className="chat-window">
      {messages.map((message) => (
        <div key={message.id} className={`message ${message.sender}`}>
          <div className="message-avatar">
            {message.sender === 'user' ? '👤' : '🤖'}
          </div>
          <div className="message-content">
            <div className="message-meta">
              <span className="message-sender">
                {message.sender === 'user' ? 'You' : 'Assistant'}
              </span>
              <span className="message-time">
                {new Date(message.timestamp).toLocaleTimeString([], {
                  hour: '2-digit',
                  minute: '2-digit'
                })}
              </span>
            </div>

            <p className="message-text">{message.text}</p>

            {message.context && (
              <div className="message-context">
                <strong>Referenced content:</strong>
                <p>{message.context.slice(0, 120)}...</p>
              </div>
            )}
          </div>
        </div>
      ))}
      <div ref={messageEndRef} />
    </div>
  )
}

export default ChatWindow
