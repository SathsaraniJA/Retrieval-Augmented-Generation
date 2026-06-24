import { useState, useRef } from 'react'
import './InputArea.css'

/**
 * InputArea Component
 * Handles message input, file uploads, and model configuration
 */
function InputArea({
  onSendMessage,
  onFileUpload,
  loading,
  uploadingFile,
  modelConfig,
  onUpdateModel
}) {
  const [message, setMessage] = useState('')
  const [showSettings, setShowSettings] = useState(false)
  const fileInputRef = useRef(null)

  /**
   * Handle sending message on button click or Enter key
   */
  const handleSend = () => {
    if (message.trim() && !loading) {
      onSendMessage(message)
      setMessage('')
    }
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSend()
    }
  }

  /**
   * Handle file selection
   */
  const handleFileSelect = (e) => {
    const files = e.target.files
    if (files.length > 0) {
      // Filter for supported file types
      const supportedFiles = Array.from(files).filter(file => {
        const ext = file.name.split('.').pop().toLowerCase()
        return ['pdf', 'txt', 'docx'].includes(ext)
      })

      if (supportedFiles.length > 0) {
        onFileUpload(supportedFiles)
      } else {
        alert('Please upload PDF, TXT, or DOCX files only')
      }
      
      // Reset file input
      fileInputRef.current.value = ''
    }
  }

  /**
   * Handle model name change
   */
  const handleModelChange = (e) => {
    onUpdateModel({
      ...modelConfig,
      modelName: e.target.value
    })
  }

  /**
   * Handle temperature change
   */
  const handleTemperatureChange = (e) => {
    onUpdateModel({
      ...modelConfig,
      temperature: parseFloat(e.target.value)
    })
  }

  /**
   * Handle top-k change
   */
  const handleTopKChange = (e) => {
    onUpdateModel({
      ...modelConfig,
      topK: parseInt(e.target.value)
    })
  }

  return (
    <div className="input-area">
      {/* Settings Panel */}
      {showSettings && (
        <div className="settings-panel">
          <div className="setting-group">
            <label htmlFor="model-select">LLM Model:</label>
            <select
              id="model-select"
              value={modelConfig.modelName}
              onChange={handleModelChange}
            >
              <option value="llama3">Llama 3</option>
              <option value="llama2">Llama 2</option>
              <option value="mistral">Mistral</option>
              <option value="neural-chat">Neural Chat</option>
            </select>
          </div>

          <div className="setting-group">
            <label htmlFor="temperature">
              Temperature: {modelConfig.temperature}
            </label>
            <input
              id="temperature"
              type="range"
              min="0"
              max="1"
              step="0.1"
              value={modelConfig.temperature}
              onChange={handleTemperatureChange}
            />
          </div>

          <div className="setting-group">
            <label htmlFor="top-k">
              Top-K: {modelConfig.topK}
            </label>
            <input
              id="top-k"
              type="range"
              min="1"
              max="50"
              step="1"
              value={modelConfig.topK}
              onChange={handleTopKChange}
            />
          </div>

          <button
            className="settings-close"
            onClick={() => setShowSettings(false)}
          >
            ✕ Close Settings
          </button>
        </div>
      )}

      {/* Input Controls */}
      <div className="input-controls">
        <button
          className="action-button upload-button"
          onClick={() => fileInputRef.current?.click()}
          disabled={uploadingFile || loading}
          title="Upload documents (PDF, TXT, DOCX)"
        >
          {uploadingFile ? '📤 Uploading...' : '📁 Upload'}
        </button>

        <button
          className="action-button settings-button"
          onClick={() => setShowSettings(!showSettings)}
          title="Model configuration"
        >
          ⚙️ Settings
        </button>

        <input
          ref={fileInputRef}
          type="file"
          multiple
          accept=".pdf,.txt,.docx"
          onChange={handleFileSelect}
          style={{ display: 'none' }}
          aria-label="File upload"
        />
      </div>

      {/* Message Input */}
      <div className="message-input-container">
        <textarea
          className="message-input"
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Ask me anything about your documents..."
          disabled={loading}
          rows="2"
        />
        <button
          className="send-button"
          onClick={handleSend}
          disabled={loading || !message.trim()}
        >
          {loading ? (
            <>
              <span className="spinner"></span>
              Thinking...
            </>
          ) : (
            '📤 Send'
          )}
        </button>
      </div>
    </div>
  )
}

export default InputArea
