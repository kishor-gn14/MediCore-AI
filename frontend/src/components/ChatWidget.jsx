import { useState, useRef, useEffect } from 'react'
import { sendChat } from '../api/medical'

const SESSION_ID = `session-${Math.random().toString(36).slice(2, 10)}`

const QUICK = [
  'What are symptoms of diabetes?',
  'How to manage high blood pressure?',
  'Find doctors in Cardiology',
  'What is a normal HbA1c level?',
  'Heart attack first aid steps',
]

function Dots() {
  return (
    <div style={{ display: 'flex', gap: 4, padding: '10px 14px' }}>
      {[0,1,2].map(i => (
        <span key={i} style={{
          width: 7, height: 7, borderRadius: '50%', background: '#1a5cff',
          animation: `bounce 1.2s ease ${i*0.2}s infinite`
        }}/>
      ))}
      <style>{`@keyframes bounce{0%,60%,100%{transform:translateY(0)}30%{transform:translateY(-5px)}}`}</style>
    </div>
  )
}

function Msg({ msg }) {
  const isBot = msg.role === 'bot'
  return (
    <div style={{
      display: 'flex', justifyContent: isBot ? 'flex-start' : 'flex-end',
      marginBottom: 10, animation: 'fadeUp 0.2s ease both'
    }}>
      {isBot && (
        <div style={{
          width: 28, height: 28, borderRadius: '50%', background: '#1a5cff',
          display: 'flex', alignItems: 'center', justifyContent: 'center',
          flexShrink: 0, marginRight: 8, marginTop: 2
        }}>
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none"
               stroke="#fff" strokeWidth="2.2" strokeLinecap="round">
            <path d="M22 12h-4l-3 9L9 3l-3 9H2"/>
          </svg>
        </div>
      )}
      <div style={{
        maxWidth: '78%', padding: '10px 14px',
        borderRadius: isBot ? '4px 14px 14px 14px' : '14px 4px 14px 14px',
        background: isBot ? '#f1f5f9' : '#1a5cff',
        color: isBot ? '#0f172a' : '#fff',
        fontSize: 13.5, lineHeight: 1.55,
        whiteSpace: 'pre-wrap', wordBreak: 'break-word'
      }}>
        {msg.text}
        {msg.flagged && (
          <div style={{
            marginTop: 6, fontSize: 11.5, color: '#dc2626',
            borderTop: '1px solid rgba(220,38,38,0.2)', paddingTop: 5
          }}>
            ⚠️ Please verify with a healthcare professional
          </div>
        )}
      </div>
    </div>
  )
}

export default function ChatWidget() {
  const [open, setOpen]         = useState(false)
  const [messages, setMessages] = useState([{
    role: 'bot',
    text: "Hi! I'm MediCore AI. Ask me about symptoms, medications, lab results, or find doctors and patient records.",
    flagged: false
  }])
  const [input, setInput]   = useState('')
  const [loading, setLoading] = useState(false)
  const [unread, setUnread] = useState(0)
  const bottomRef = useRef(null)
  const inputRef  = useRef(null)

  useEffect(() => { bottomRef.current?.scrollIntoView({ behavior: 'smooth' }) }, [messages, loading])
  useEffect(() => { if (open) { setUnread(0); setTimeout(() => inputRef.current?.focus(), 150) } }, [open])

  const send = async (text) => {
    const msg = (text || input).trim()
    if (!msg || loading) return
    setInput('')
    setMessages(prev => [...prev, { role: 'user', text: msg }])
    setLoading(true)
    try {
      const data = await sendChat(msg, SESSION_ID)
      setMessages(prev => [...prev, {
        role: 'bot',
        text: data.response.replace(/⚠️.*$/s, '').trim(),
        flagged: data.is_flagged
      }])
      if (!open) setUnread(n => n + 1)
    } catch (err) {
      setMessages(prev => [...prev, {
        role: 'bot', text: `Sorry, I couldn't reach the server.\n(${err.message})`, flagged: false
      }])
    } finally {
      setLoading(false)
    }
  }

  const onKey = e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); send() } }

  return (
    <>
      {/* Floating button */}
      <button onClick={() => setOpen(o => !o)}
        aria-label={open ? 'Close chat' : 'Open medical assistant'}
        style={{
          position: 'fixed', bottom: 28, right: 28, zIndex: 1000,
          width: 56, height: 56, borderRadius: '50%',
          background: open ? '#0f172a' : '#1a5cff',
          boxShadow: '0 4px 20px rgba(26,92,255,0.35)',
          display: 'flex', alignItems: 'center', justifyContent: 'center',
          transition: 'background 0.2s', border: 'none', cursor: 'pointer'
        }}>
        {open
          ? <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth="2.2" strokeLinecap="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
          : <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth="2" strokeLinecap="round"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>
        }
        {!open && unread > 0 && (
          <span style={{
            position: 'absolute', top: -2, right: -2,
            background: '#dc2626', color: '#fff',
            borderRadius: '50%', width: 18, height: 18,
            fontSize: 11, fontWeight: 600,
            display: 'flex', alignItems: 'center', justifyContent: 'center',
            border: '2px solid #fff'
          }}>{unread}</span>
        )}
      </button>

      {/* Chat panel */}
      {open && (
        <div style={{
          position: 'fixed', bottom: 96, right: 28, zIndex: 999,
          width: 385, maxHeight: '72vh',
          display: 'flex', flexDirection: 'column',
          background: '#fff', borderRadius: 20,
          boxShadow: '0 8px 40px rgba(0,0,0,0.15)',
          border: '1px solid #e2e8f0', overflow: 'hidden',
          animation: 'slideUp 0.22s cubic-bezier(0.34,1.56,0.64,1) both'
        }}>
          <style>{`
            @keyframes slideUp{from{opacity:0;transform:translateY(16px) scale(0.96)}to{opacity:1;transform:translateY(0) scale(1)}}
            @keyframes fadeUp{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:translateY(0)}}
          `}</style>

          {/* Header */}
          <div style={{ background: '#0f172a', padding: '14px 18px',
                        display: 'flex', alignItems: 'center', gap: 10 }}>
            <div style={{
              width: 36, height: 36, borderRadius: '50%', background: '#1a5cff',
              display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0
            }}>
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none"
                   stroke="#fff" strokeWidth="2.2" strokeLinecap="round">
                <path d="M22 12h-4l-3 9L9 3l-3 9H2"/>
              </svg>
            </div>
            <div>
              <div style={{ color: '#fff', fontWeight: 600, fontSize: 14,
                            fontFamily: 'Sora, sans-serif' }}>MediCore AI Assistant</div>
              <div style={{ color: 'rgba(255,255,255,0.45)', fontSize: 12 }}>
                Medical knowledge + RAG + LangGraph
              </div>
            </div>
            <div style={{ marginLeft: 'auto', display: 'flex', alignItems: 'center', gap: 5 }}>
              <span style={{ width: 7, height: 7, borderRadius: '50%', background: '#22c55e',
                             boxShadow: '0 0 0 2px rgba(34,197,94,0.3)' }}/>
              <span style={{ color: 'rgba(255,255,255,0.4)', fontSize: 12 }}>Online</span>
            </div>
          </div>

          {/* Messages */}
          <div style={{ flex: 1, overflowY: 'auto', padding: '14px 12px 8px',
                        display: 'flex', flexDirection: 'column' }}>
            {messages.map((m, i) => <Msg key={i} msg={m} />)}
            {loading && (
              <div style={{ display: 'flex', justifyContent: 'flex-start', marginBottom: 8 }}>
                <div style={{ width: 28, height: 28, borderRadius: '50%', background: '#1a5cff',
                              display: 'flex', alignItems: 'center', justifyContent: 'center',
                              flexShrink: 0, marginRight: 8, marginTop: 2 }}>
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none"
                       stroke="#fff" strokeWidth="2.2" strokeLinecap="round">
                    <path d="M22 12h-4l-3 9L9 3l-3 9H2"/>
                  </svg>
                </div>
                <div style={{ background: '#f1f5f9', borderRadius: '4px 14px 14px 14px' }}>
                  <Dots />
                </div>
              </div>
            )}
            <div ref={bottomRef} />
          </div>

          {/* Quick replies */}
          {messages.length === 1 && (
            <div style={{ padding: '0 12px 10px', display: 'flex', flexWrap: 'wrap', gap: 5 }}>
              {QUICK.map(q => (
                <button key={q} onClick={() => send(q)} style={{
                  padding: '4px 10px', borderRadius: 99,
                  border: '1px solid #e2e8f0', background: '#f8fafc',
                  fontSize: 11.5, color: '#0f172a', cursor: 'pointer',
                  fontFamily: 'Inter, sans-serif', transition: 'background 0.15s'
                }}
                onMouseEnter={e => e.target.style.background = '#eff6ff'}
                onMouseLeave={e => e.target.style.background = '#f8fafc'}
                >{q}</button>
              ))}
            </div>
          )}

          {/* Input */}
          <div style={{ padding: '10px 12px 12px', borderTop: '1px solid #e2e8f0',
                        display: 'flex', gap: 8, alignItems: 'flex-end' }}>
            <textarea
              ref={inputRef} value={input}
              onChange={e => setInput(e.target.value)} onKeyDown={onKey}
              placeholder="Ask about symptoms, medications, patients..."
              rows={1} style={{
                flex: 1, padding: '9px 12px', borderRadius: 12,
                border: '1px solid #e2e8f0', fontSize: 13.5,
                resize: 'none', fontFamily: 'Inter, sans-serif',
                color: '#0f172a', background: '#f8fafc',
                lineHeight: 1.5, maxHeight: 100, overflowY: 'auto',
                transition: 'border-color 0.18s'
              }}
              onFocus={e => e.target.style.borderColor = '#1a5cff'}
              onBlur={e => e.target.style.borderColor = '#e2e8f0'}
            />
            <button onClick={() => send()} disabled={!input.trim() || loading}
              style={{
                width: 38, height: 38, borderRadius: '50%', border: 'none',
                background: input.trim() && !loading ? '#1a5cff' : '#e2e8f0',
                display: 'flex', alignItems: 'center', justifyContent: 'center',
                transition: 'background 0.18s', flexShrink: 0,
                cursor: input.trim() && !loading ? 'pointer' : 'not-allowed'
              }}>
              {loading
                ? <div style={{ width: 14, height: 14, border: '2px solid rgba(255,255,255,0.3)', borderTopColor: '#fff', borderRadius: '50%', animation: 'spin 0.7s linear infinite' }}/>
                : <svg width="16" height="16" viewBox="0 0 24 24" fill="none"
                       stroke={input.trim() ? '#fff' : '#aaa'} strokeWidth="2.2" strokeLinecap="round">
                    <line x1="22" y1="2" x2="11" y2="13"/>
                    <polygon points="22 2 15 22 11 13 2 9 22 2"/>
                  </svg>
              }
            </button>
          </div>
        </div>
      )}
    </>
  )
}