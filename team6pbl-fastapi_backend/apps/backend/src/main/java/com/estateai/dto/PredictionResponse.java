package com.estateai.dto;

import java.math.BigDecimal;
import java.util.List;
import java.util.UUID;

public record PredictionResponse(
        UUID predictionId,
        BigDecimal estimatedValue,
        String currency,
        double confidence,
        String modelVersion,
        List<String> explanation
) {}
