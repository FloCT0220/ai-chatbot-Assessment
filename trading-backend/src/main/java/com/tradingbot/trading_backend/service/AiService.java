package com.tradingbot.trading_backend.service;

import com.tradingbot.trading_backend.model.ChatRequest;
import com.tradingbot.trading_backend.model.ChatResponse;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.web.reactive.function.client.WebClient;
import reactor.core.publisher.Mono;

@Service
public class AiService {

    private final WebClient aiWebClient;

    @Autowired
    public AiService(WebClient aiWebClient) {
        this.aiWebClient = aiWebClient;
    }

    /**
     * Forwards the user's message to the Python AI microservice and returns the response.
     *
     * @param userMessage the trading question from the frontend
     * @return ChatResponse containing the AI's reply
     */
    public ChatResponse getAiReply(String userMessage) {
        ChatRequest request = new ChatRequest(userMessage);

        try {
            ChatResponse response = aiWebClient
                    .post()
                    .uri("/api/ai/chat")
                    .body(Mono.just(request), ChatRequest.class)
                    .retrieve()
                    .bodyToMono(ChatResponse.class)
                    .block(); // Blocking call — fine for this assessment

            return response != null ? response : fallbackResponse();

        } catch (Exception e) {
            System.err.println("Error contacting AI service: " + e.getMessage());
            ChatResponse fallback = fallbackResponse();
            fallback.setError("AI service temporarily unavailable. Using fallback.");
            return fallback;
        }
    }

    private ChatResponse fallbackResponse() {
        ChatResponse response = new ChatResponse();
        response.setReply(
            "⚠️ Our AI service is currently warming up. Please try again in a moment. " +
            "In the meantime, remember: always trade with a plan and manage your risk!"
        );
        response.setSource("backend-fallback");
        return response;
    }
}
