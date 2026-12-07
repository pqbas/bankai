import { ArrowUp, Lock, UserRound } from "lucide-react";
import { useEffect, useRef, useState } from "react";
import Markdown from "react-markdown";
import { resume, sendMessage } from "./api.js";
import {
  ACTIONS,
  ActionCard,
  BrandMark,
  CardList,
  TransactionTable,
  TypingIndicator,
  interruptComponents,
} from "./components.jsx";

function greeting() {
  const hour = new Date().getHours();
  if (hour < 12) {
    return "Buenos días";
  }
  if (hour < 19) {
    return "Buenas tardes";
  }
  return "Buenas noches";
}

export default function App() {
  const [messages, setMessages] = useState([]);
  const [pending, setPending] = useState(null);
  const [loading, setLoading] = useState(false);
  const [text, setText] = useState("");
  const bottom = useRef(null);

  useEffect(() => {
    bottom.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, pending, loading]);

  function addMessage(message) {
    setMessages((previous) => [...previous, message]);
  }

  async function run(request) {
    setLoading(true);
    const response = await request;
    setLoading(false);

    if (response.interrupt) {
      setPending(response.interrupt);
      return;
    }

    addMessage({
      role: "agent",
      text: response.reply,
      cards: response.cards,
      transactions: response.transactions,
    });
  }

  function say(message) {
    addMessage({ role: "user", text: message });
    setPending(null);
    run(sendMessage(message));
  }

  function send(event) {
    event.preventDefault();
    if (!text.trim() || loading) {
      return;
    }
    say(text);
    setText("");
  }

  function choose(choice, label) {
    addMessage({ role: "user", text: label });
    setPending(null);
    run(resume(choice));
  }

  const Widget = pending ? interruptComponents[pending.type] : null;

  return (
    <div className="app">
      <header className="header">
        <span className="peer-name">Bankai</span>
        <span className="peer-status">
          <span className="dot" />
          En línea
        </span>
      </header>

      <main className="messages">
        {messages.length === 0 && (
          <div className="greeting">
            <h1>{greeting()}</h1>
            <p>Soy Bankai. Te ayudo con tus tarjetas, tus movimientos y los cargos que no reconoces.</p>
            <div className="actions">
              {ACTIONS.map((action) => (
                <ActionCard key={action.title} {...action} onClick={() => say(action.prompt)} />
              ))}
            </div>
          </div>
        )}

        {messages.map((message, i) => (
          <div key={i} className={`message ${message.role}`}>
            {message.role === "agent" ? (
              <BrandMark />
            ) : (
              <span className="user-avatar">
                <UserRound size={16} strokeWidth={2} />
              </span>
            )}
            <div className="message-body">
              <div className="message-content">
                <Markdown>{message.text}</Markdown>
              </div>
              {message.cards && <CardList cards={message.cards} />}
              {message.transactions && <TransactionTable transactions={message.transactions} />}
            </div>
          </div>
        ))}

        {Widget && (
          <div className="message agent">
            <BrandMark />
            <div className="message-body">
              <Widget value={pending} onChoose={choose} />
            </div>
          </div>
        )}

        {loading && (
          <div className="message agent">
            <BrandMark />
            <div className="message-body">
              <TypingIndicator />
            </div>
          </div>
        )}

        <div ref={bottom} />
      </main>

      <footer className="composer">
        <form className="input" onSubmit={send}>
          <input value={text} onChange={(event) => setText(event.target.value)} placeholder="Escribe tu mensaje…" />
          <button className="send" disabled={loading || !text.trim()}>
            <ArrowUp size={18} strokeWidth={2.2} />
          </button>
        </form>
        <p className="secure">
          <Lock size={12} strokeWidth={2} />
          Conversación protegida. Bankai nunca te pedirá tus claves.
        </p>
      </footer>
    </div>
  );
}
