package com.estateai.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import java.util.List;

public record MlPredictionRequest(
        String address,
        String city,
        String country,
        @JsonProperty("area_sqm") double areaSqm,
        int rooms,
        @JsonProperty("year_built") Integer yearBuilt,
        @JsonProperty("image_urls") List<String> imageUrls
) {}
