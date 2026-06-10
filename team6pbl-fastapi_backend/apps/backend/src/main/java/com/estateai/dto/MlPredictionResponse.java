package com.estateai.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import java.math.BigDecimal;
import java.util.List;

public record MlPredictionResponse(
        @JsonProperty("estimated_value") BigDecimal estimatedValue,
        String currency,
        double confidence,
        @JsonProperty("model_version") String modelVersion,
        List<String> explanation
) {}
