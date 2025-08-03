import { useEffect, useState } from "react";
import { MessageService } from "../requestsHandlers/messageService";
import { BASE_URL } from "../requestsHandlers/apiConfig";
import { Message } from "../models/message";

const messageService = new MessageService(BASE_URL)

export const MessagesButton = () => {
    const [messages, setMessages] = useState<Message[]>([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);

    const handleClick = async() => {
        setLoading(true);
        setError(null);
        try {
            const messages = await messageService.getMessages()
            setMessages(messages)
        }
        catch(err) {
            setError("Failed to get messages")
        }
        finally {
            setLoading(false)
        }
    };

    return (
        <div>
            <button onClick={handleClick}>
                {loading ? "Currently loading": "Get messages"}
            </button>
                  {error && <p style={{ color: "red" }}>{error}</p>}
            <ul>
                {messages.map((msg) => (
                    <li key={msg.id}>
                        <p>{msg.name}: {msg.content}</p>
                    </li>
                ))}
            </ul>
        </div>
    )
}