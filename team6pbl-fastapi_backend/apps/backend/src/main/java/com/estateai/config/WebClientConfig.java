package com.estateai.config;

import org.springframework.boot.context.properties.EnableConfigurationProperties;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.web.reactive.function.client.WebClient;

@Configuration
@EnableConfigurationProperties(AppProperties.class)
public class WebClientConfig {
    @Bean
    WebClient mlWebClient(AppProperties properties) {
        return WebClient.builder()
                .baseUrl(properties.mlService().baseUrl())
                .build();
    }
}
