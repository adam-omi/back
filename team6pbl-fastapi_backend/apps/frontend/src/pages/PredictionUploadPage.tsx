import { Loader2, Sparkles } from 'lucide-react';
import { FormEvent, useState } from 'react';
import { uploadPredictionImages } from '../api/predictions';
import { usePrediction } from '../hooks/usePrediction';
import { formatCurrency } from '../lib/format';
import type { PredictionRequest } from '../types/prediction';

const initialForm: PredictionRequest = {
  address: '10 Market Street',
  city: 'Warsaw',
  country: 'PL',
  areaSqm: 70,
  rooms: 3,
  yearBuilt: 2015,
  imageUrls: [],
};

export function PredictionUploadPage() {
  const [form, setForm] = useState(initialForm);
  const [imageFiles, setImageFiles] = useState<File[]>([]);
  const [uploadError, setUploadError] = useState<string | null>(null);
  const [isUploading, setIsUploading] = useState(false);
  const prediction = usePrediction();

  function update<K extends keyof PredictionRequest>(key: K, value: PredictionRequest[K]) {
    setForm((current) => ({ ...current, [key]: value }));
  }

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setUploadError(null);
    setIsUploading(true);

    try {
      const uploadedImages = imageFiles.length > 0 ? await uploadPredictionImages(imageFiles) : [];
      prediction.mutate({
        ...form,
        imageUrls: uploadedImages.map((image) => image.url),
      });
    } catch {
      setUploadError('Image upload failed. Check MinIO and backend health, then try again.');
    } finally {
      setIsUploading(false);
    }
  }

  const isBusy = prediction.isPending || isUploading;

  return (
    <div className="grid gap-6 lg:grid-cols-[1fr_380px]">
      <form onSubmit={onSubmit} className="rounded-lg border border-black/10 bg-white p-6">
        <div className="mb-6">
          <p className="text-sm font-semibold uppercase tracking-[0.2em] text-[#1f7a5a]">Valuation request</p>
          <h2 className="mt-2 text-3xl font-semibold">Property details</h2>
        </div>

        <div className="grid gap-4 md:grid-cols-2">
          <label className="grid gap-2">
            <span className="text-sm font-medium">Address</span>
            <input className="rounded-md border border-black/15 px-3 py-2" value={form.address} onChange={(e) => update('address', e.target.value)} required />
          </label>
          <label className="grid gap-2">
            <span className="text-sm font-medium">City</span>
            <input className="rounded-md border border-black/15 px-3 py-2" value={form.city} onChange={(e) => update('city', e.target.value)} required />
          </label>
          <label className="grid gap-2">
            <span className="text-sm font-medium">Country</span>
            <input className="rounded-md border border-black/15 px-3 py-2" value={form.country} onChange={(e) => update('country', e.target.value)} required />
          </label>
          <label className="grid gap-2">
            <span className="text-sm font-medium">Area sqm</span>
            <input className="rounded-md border border-black/15 px-3 py-2" type="number" min="1" value={form.areaSqm} onChange={(e) => update('areaSqm', Number(e.target.value))} required />
          </label>
          <label className="grid gap-2">
            <span className="text-sm font-medium">Rooms</span>
            <input className="rounded-md border border-black/15 px-3 py-2" type="number" min="1" value={form.rooms} onChange={(e) => update('rooms', Number(e.target.value))} required />
          </label>
          <label className="grid gap-2">
            <span className="text-sm font-medium">Year built</span>
            <input className="rounded-md border border-black/15 px-3 py-2" type="number" min="1800" value={form.yearBuilt ?? ''} onChange={(e) => update('yearBuilt', Number(e.target.value))} />
          </label>
          <label className="grid gap-2 md:col-span-2">
            <span className="text-sm font-medium">Images</span>
            <input
              className="rounded-md border border-black/15 px-3 py-2"
              type="file"
              accept="image/png,image/jpeg,image/gif,image/webp"
              multiple
              onChange={(e) => setImageFiles(Array.from(e.target.files ?? []))}
            />
          </label>
        </div>

        {imageFiles.length > 0 ? <p className="mt-3 text-sm text-black/60">{imageFiles.length} image{imageFiles.length === 1 ? '' : 's'} selected</p> : null}
        {uploadError ? <p className="mt-4 rounded-md bg-red-50 p-3 text-sm text-red-700">{uploadError}</p> : null}

        <button
          className="mt-6 inline-flex items-center gap-2 rounded-md bg-[#17201b] px-4 py-3 font-semibold text-white disabled:cursor-not-allowed disabled:opacity-60"
          disabled={isBusy}
          type="submit"
        >
          {isBusy ? <Loader2 className="animate-spin" size={18} aria-hidden="true" /> : <Sparkles size={18} aria-hidden="true" />}
          {isUploading ? 'Uploading images' : 'Estimate value'}
        </button>
      </form>

      <aside className="rounded-lg border border-black/10 bg-white p-6">
        <p className="text-sm font-semibold uppercase tracking-[0.2em] text-[#c5802b]">Result</p>
        {prediction.data ? (
          <div className="mt-5 space-y-4">
            <div>
              <p className="text-sm text-black/55">Estimated value</p>
              <p className="text-4xl font-semibold">{formatCurrency(prediction.data.estimatedValue, prediction.data.currency)}</p>
            </div>
            <p className="text-sm text-black/60">Confidence: {Math.round(prediction.data.confidence * 100)}%</p>
            <ul className="space-y-2 text-sm leading-6 text-black/70">
              {prediction.data.explanation.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
          </div>
        ) : (
          <p className="mt-5 leading-7 text-black/60">Submit a property to see the backend and ML-service prediction response.</p>
        )}
        {prediction.error ? <p className="mt-4 rounded-md bg-red-50 p-3 text-sm text-red-700">Prediction failed. Check service health and try again.</p> : null}
      </aside>
    </div>
  );
}
