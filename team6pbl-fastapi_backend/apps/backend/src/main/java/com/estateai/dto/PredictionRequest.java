package com.estateai.dto;

import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Positive;
import java.util.List;

public record PredictionRequest(
        @NotBlank String address,
        @NotBlank String city,
        @NotBlank String country,
        @NotNull @Positive Double areaSqm,
        @NotNull @Min(1) Integer rooms,
        @Min(1800) Integer yearBuilt,
        List<String> imageUrls
) {}
