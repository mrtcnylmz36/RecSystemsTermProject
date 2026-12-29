import { useState } from "react";

function ChatPanel() {
  const [mesaj, setMesaj] = useState("");

  return (
    <div className="mt-4 flex flex-1 flex-col gap-4">
      <div className="chat chat-start">
        <div className="chat-bubble">Merhaba! Nasıl bir araç arıyorsunuz?</div>
      </div>

      <textarea
        className="textarea w-full mt-auto"
        placeholder="Araç talebinizi yazın..."
        value={mesaj}
        onChange={(event) => setMesaj(event.target.value)}
      />
    </div>
  );
}

export default ChatPanel;
