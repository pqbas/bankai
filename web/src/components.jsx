import { CircleAlert, CreditCard, List, Lock } from "lucide-react";

export const ACTIONS = [
  { icon: CreditCard, tint: "green", title: "Mis tarjetas", description: "Ver el estado de tus tarjetas", prompt: "Quiero ver mis tarjetas" },
  { icon: List, tint: "blue", title: "Movimientos", description: "Revisar los últimos cargos", prompt: "Quiero ver mis movimientos" },
  { icon: Lock, tint: "amber", title: "Bloquear tarjeta", description: "Bloquéala si la perdiste", prompt: "Quiero bloquear mi tarjeta" },
  { icon: CircleAlert, tint: "red", title: "Cargo no reconocido", description: "Reporta una compra extraña", prompt: "No reconozco un cargo en mi tarjeta" },
];

export function BrandMark({ size = 26 }) {
  return (
    <div className="brand-mark" style={{ width: size, height: size }}>
      <CreditCard size={size * 0.55} color="white" strokeWidth={2} />
    </div>
  );
}

export function ActionCard({ icon: Icon, tint, title, description, onClick }) {
  return (
    <button className="action-card" onClick={onClick}>
      <span className={`action-icon tint-${tint}`}>
        <Icon size={18} strokeWidth={1.8} />
      </span>
      <span className="action-text">
        <span className="action-title">{title}</span>
        <span className="action-description">{description}</span>
      </span>
    </button>
  );
}

function CardPicker({ value, onChoose }) {
  return (
    <div className="widget">
      <p className="widget-title">¿Sobre qué tarjeta es?</p>
      <div className="widget-grid">
        {value.cards.map((last4) => (
          <ActionCard
            key={last4}
            icon={CreditCard}
            tint="green"
            title={`•••• ${last4}`}
            description="Elegir esta tarjeta"
            onClick={() => onChoose(last4, `•••• ${last4}`)}
          />
        ))}
      </div>
    </div>
  );
}

function BlockButton({ value, onChoose }) {
  return (
    <div className="widget">
      <p className="widget-title">¿Bloqueamos la tarjeta •••• {value.last4}?</p>
      <p className="widget-note">El bloqueo impide nuevas compras con esta tarjeta.</p>
      <div className="widget-buttons">
        <button className="button destructive" onClick={() => onChoose("approve", `Bloquear •••• ${value.last4}`)}>
          Bloquear •••• {value.last4}
        </button>
        <button className="button secondary" onClick={() => onChoose("reject", "No bloquear")}>
          No bloquear
        </button>
      </div>
    </div>
  );
}

const STATUS = { active: "Activa", blocked: "Bloqueada" };

export function CardList({ cards }) {
  return (
    <div className="data-card">
      {cards.map((card) => (
        <div key={card.last4} className="data-row">
          <span className="action-icon tint-green">
            <CreditCard size={16} strokeWidth={1.8} />
          </span>
          <span className="data-main">
            <span className="action-title">•••• {card.last4}</span>
            <span className="action-description">{card.type}</span>
          </span>
          <span className={`status ${card.status}`}>{STATUS[card.status] ?? card.status}</span>
        </div>
      ))}
    </div>
  );
}

export function TransactionTable({ transactions }) {
  return (
    <div className="data-card">
      {transactions.map((tx, i) => (
        <div key={i} className="data-row">
          <span className="data-main">
            <span className="action-title">{tx.merchant}</span>
            <span className="action-description">{tx.date}</span>
          </span>
          <span className="amount">{tx.amount.toFixed(2)}</span>
        </div>
      ))}
    </div>
  );
}

export function TypingIndicator() {
  return (
    <span className="typing">
      <span />
      <span />
      <span />
    </span>
  );
}

export const interruptComponents = {
  select_card: CardPicker,
  confirm_block: BlockButton,
};
