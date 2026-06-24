package com.tradingbot.trading_backend.controller;

import com.tradingbot.trading_backend.model.ChatRequest;
import com.tradingbot.trading_backend.model.ChatResponse;
import com.tradingbot.trading_backend.service.AiService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api")
public class ChatController {

    private final AiService aiService;

    @Autowired
    public ChatController(AiService aiService) {
        this.aiService = aiService;
    }

    /**
     * Health check — verify the backend is running.
     * GET http://localhost:8080/api/health
     */
    @GetMapping("/health")
    public ResponseEntity<String> health() {
        return ResponseEntity.ok("Trading Backend is running ✅");
    }

    /**
     * Main chat endpoint — accepts a user message, returns AI trading advice.
     * POST http://localhost:8080/api/chat
     *
     * Request body: { "message": "Should I buy Bitcoin?" }
     */
    @PostMapping("/chat")
    public ResponseEntity<ChatResponse> chat(@RequestBody ChatRequest request) {
        if (request.getMessage() == null || request.getMessage().isBlank()) {
            ChatResponse error = new ChatResponse();
            error.setReply("Please provide a trading question.");
            error.setSource("validation");
            return ResponseEntity.badRequest().body(error);
        }

        ChatResponse response = aiService.getAiReply(request.getMessage());
        return ResponseEntity.ok(response);
    }
}
