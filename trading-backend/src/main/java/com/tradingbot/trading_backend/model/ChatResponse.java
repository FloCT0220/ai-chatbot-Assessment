package com.tradingbot.trading_backend.model;

public class ChatResponse {
    private String reply;
    private String source;
    private String error;

    public ChatResponse() {}

    public String getReply() { return reply; }
    public void setReply(String reply) { this.reply = reply; }

    public String getSource() { return source; }
    public void setSource(String source) { this.source = source; }

    public String getError() { return error; }
    public void setError(String error) { this.error = error; }
}
