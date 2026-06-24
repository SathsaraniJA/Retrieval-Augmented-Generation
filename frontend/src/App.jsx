import { useState, useRef, useEffect } from 'react'
import axios from 'axios'
import ChatWindow from './components/ChatWindow'
import InputArea from './components/InputArea'
import './App.css'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

function App() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      text: "Hello! I'm your RAG Chatbot. Upload documents and ask me questions about them.",
      sender: 'bot',
      timestamp: new Date()
    }
  ])
  const [loading, setLoading] = useState(false)
  const [uploadingFile, setUploadingFile] = useState(false)
  const [modelConfig, setModelConfig] = useState({
    modelName: 'llama3',
    temperature: 0.7,
    topK: 10
  })
  const [documentStatus, setDocumentStatus] = useState({
    uploadedCount: 0,
    lastUpload: 'Never'
  })
  const messageEndRef = useRef(null)

  useEffect(() => {
    messageEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const handleSendMessage = async (userMessage) => {
    if (!userMessage.trim()) return

    const newUserMessage = {
      id: messages.length + 1,
      text: userMessage,
      sender: 'user',
      timestamp: new Date()
    }
    setMessages(prev => [...prev, newUserMessage])
    setLoading(true)

    try {
      const response = await axios.post(`${API_BASE_URL}/api/chat`, {
        message: userMessage,
        model: modelConfig.modelName
      }, {
        headers: {
          'Content-Type': 'application/json'
        }
      })

      const botMessage = {
        id: messages.length + 2,
        text: response.data.response,
        sender: 'bot',
        timestamp: new Date(),
        context: response.data.context
      }
      setMessages(prev => [...prev, botMessage])
    } catch (error) {
      console.error('Error sending message:', error)
      const errorMessage = {
        id: messages.length + 2,
        text: 'Sorry, I encountered an error processing your message. Please try again.',
        sender: 'bot',
        timestamp: new Date()
      }
      setMessages(prev => [...prev, errorMessage])
    } finally {
      setLoading(false)
    }
  }

  const handleFileUpload = async (files) => {
    if (files.length === 0) return

    setUploadingFile(true)
    const formData = new FormData()

    for (let file of files) {
      formData.append('files', file)
    }

    try {
      const response = await axios.post(`${API_BASE_URL}/api/documents/upload`, formData)

      setDocumentStatus({
        uploadedCount: response.data.uploadedCount,
        lastUpload: new Date().toLocaleString()
      })

      const successMessage = {
        id: messages.length + 1,
        text: `Successfully uploaded ${response.data.uploadedCount} document(s). Ready to answer questions!`,
        sender: 'bot',
        timestamp: new Date()
      }
      setMessages(prev => [...prev, successMessage])
    } catch (error) {
      console.error('Error uploading file:', error)
      const detail = error.response?.data?.detail || error.message || 'Please try again.'
      const errorMessage = {
        id: messages.length + 1,
        text: `Error uploading document: ${detail}`,
        sender: 'bot',
        timestamp: new Date()
      }
      setMessages(prev => [...prev, errorMessage])
    } finally {
      setUploadingFile(false)
    }
  }

  const handleUpdateModel = (newConfig) => {
    setModelConfig(newConfig)
  }

  return (
    <div className="app-container">
      <div className="chat-interface">
        <header className="app-header">
          <div className="header-left">
            <div className="eyebrow">Retrieval Augmented Generation</div>
            <h1>RAG Chatbot</h1>
            <p className="subtitle">Upload documents, explore knowledge, and get answers instantly.</p>
          </div>

          <div className="header-right">
            <span className="status-pill">Live</span>
            <span className="support-pill">PDF · DOCX · TXT</span>
          </div>
        </header>

        <div className="chat-grid">
          <main className="chat-body">
            <ChatWindow messages={messages} messageEndRef={messageEndRef} />
            <InputArea
              onSendMessage={handleSendMessage}
              onFileUpload={handleFileUpload}
              loading={loading}
              uploadingFile={uploadingFile}
              modelConfig={modelConfig}
              onUpdateModel={handleUpdateModel}
            />
          </main>

          <aside className="sidebar">
            <div className="sidebar-card">
              <h2>How to use</h2>
              <p>Upload your documents, then ask questions in the chat. The bot will search your content and answer using the most relevant text.</p>
              <ul>
                <li>Upload PDF, DOCX, or TXT files</li>
                <li>Use clear, specific questions</li>
                <li>Adjust model settings for different behavior</li>
              </ul>
            </div>

            <div className="sidebar-card card-highlight">
              <h3>Document status</h3>
              <div className="status-row">
                <span>Uploaded</span>
                <strong>{documentStatus.uploadedCount}</strong>
              </div>
              <div className="status-row">
                <span>Last upload</span>
                <strong>{documentStatus.lastUpload}</strong>
              </div>
            </div>

            <div className="sidebar-card">
              <h3>Pro tip</h3>
              <p>Smaller documents are faster to process. For best results, upload only relevant files and ask precise questions.</p>
            </div>
          </aside>
        </div>
      </div>
    </div>
  )
}

export default App
