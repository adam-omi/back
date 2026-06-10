package com.estateai.client;

import com.estateai.dto.MlPredictionRequest;
import com.estateai.dto.MlPredictionResponse;
import org.springframework.stereotype.Component;
import org.springframework.web.reactive.function.client.WebClient;

@Component
public class MlServiceClient {
    private final WebClient mlWebClient;

    public MlServiceClient(WebClient mlWebClient) {
        this.mlWebClient = mlWebClient;
    }

    public MlPredictionResponse predict(MlPredictionRequest request) {
        return mlWebClient.post()
                .uri("/api/v1/predict")
                .bodyValue(request)
                .retrieve()
                .bodyToMono(MlPredictionResponse.class)
                .block();
    }
}
