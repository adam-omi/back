export interface PredictionRequest {
  address: string;
  city: string;
  country: string;
  areaSqm: number;
  rooms: number;
  yearBuilt?: number;
  imageUrls: string[];
}

export interface PredictionResponse {
  predictionId: string;
  estimatedValue: number;
  currency: string;
  confidence: number;
  modelVersion: string;
  explanation: string[];
}

export interface ImageUploadResponse {
  fileName: string;
  objectKey: string;
  url: string;
}
