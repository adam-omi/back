import { apiClient } from './client';
import type { ImageUploadResponse, PredictionRequest, PredictionResponse } from '../types/prediction';

export async function createPrediction(payload: PredictionRequest): Promise<PredictionResponse> {
  const response = await apiClient.post<PredictionResponse>('/predictions', payload);
  return response.data;
}

export async function uploadPredictionImages(files: File[]): Promise<ImageUploadResponse[]> {
  const body = new FormData();
  files.forEach((file) => body.append('files', file));

  const response = await apiClient.post<ImageUploadResponse[]>('/uploads/images', body, { timeout: 60_000 });
  return response.data;
}
