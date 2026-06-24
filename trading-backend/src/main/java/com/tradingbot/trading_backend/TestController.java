package com.tradingbot.trading_backend;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class TestController {

    // When you visit http://localhost:8080/api/test, this method runs
    @GetMapping("/api/test")
    public String testConnection() {
        return "Backend is connected and working!";
    }
}
