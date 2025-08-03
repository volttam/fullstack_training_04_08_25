import axios from "axios";
import log from "loglevel";
import { Message } from "../models/message";


export class MessageService{
    private baseUrl: string;

    constructor(baseUrl: string) {
        this.baseUrl = baseUrl
    }

    async getMessages() {
        log.info("Getting all messages");
        try {
            const response = await axios.get(`${this.baseUrl}/messages`);
            const messages = response.data.map(
                (msg: any): Message => ({
                    id: msg.id,
                    name: msg.name,
                    content: msg.content
                })
            );
            return messages;
        } catch (error: any) {
            log.error("Failed to fetch messages:", error.message || error);
            throw new Error("Unable to retrieve messages at this time.");
        }
    }

}