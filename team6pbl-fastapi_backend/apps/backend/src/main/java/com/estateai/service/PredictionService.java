package com.estateai.service;

import com.estateai.client.MlServiceClient;
import com.estateai.dto.MlPredictionRequest;
import com.estateai.dto.MlPredictionResponse;
import com.estateai.dto.PredictionRequest;
import com.estateai.dto.PredictionResponse;
import com.estateai.model.Prediction;
import com.estateai.repository.PredictionRepository;
import java.util.List;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class PredictionService {
    private final PredictionRepository predictionRepository;
    private final MlServiceClient mlServiceClient;

    public PredictionService(PredictionRepository predictionRepository, MlServiceClient mlServiceClient) {
        this.predictionRepository = predictionRepository;
        this.mlServiceClient = mlServiceClient;
    }

    @Transactional
    public PredictionResponse createPrediction(PredictionRequest request) {
        Prediction prediction = new Prediction();
        prediction.setAddress(request.address());
        prediction.setCity(request.city());
        prediction.setCountry(request.country());
        prediction.setAreaSqm(request.areaSqm());
        prediction.setRooms(request.rooms());
        prediction.setYearBuilt(request.yearBuilt());
        prediction.setImageUrls(request.imageUrls() == null ? List.of() : request.imageUrls());

        MlPredictionResponse mlResponse = mlServiceClient.predict(new MlPredictionRequest(
                request.address(),
                request.city(),
                request.country(),
                request.areaSqm(),
                request.rooms(),
                request.yearBuilt(),
                request.imageUrls() == null ? List.of() : request.imageUrls()
        ));

        prediction.setEstimatedValue(mlResponse.estimatedValue());
        prediction.setCurrency(mlResponse.currency());
        prediction.setConfidence(mlResponse.confidence());
        prediction.setModelVersion(mlResponse.modelVersion());
        Prediction saved = predictionRepository.save(prediction);

        return new PredictionResponse(
                saved.getId(),
                mlResponse.estimatedValue(),
                mlResponse.currency(),
                mlResponse.confidence(),
                mlResponse.modelVersion(),
                mlResponse.explanation()
        );
    }
}
