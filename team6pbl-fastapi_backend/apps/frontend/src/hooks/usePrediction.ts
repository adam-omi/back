import { useMutation } from '@tanstack/react-query';
import { createPrediction } from '../api/predictions';

export function usePrediction() {
  return useMutation({
    mutationFn: createPrediction,
  });
}
