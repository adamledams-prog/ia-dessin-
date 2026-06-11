export interface Prediction {
  type: "prediction";
  session_id: string;
  label: string;
  confidence: number;
  top_k: { label: string; confidence: number }[];
  above_threshold: boolean;
}

export interface Stats {
  total_drawings: number;
  total_categories: number;
  corrected_drawings: number;
  learning_progress: number;
}

export interface Category {
  id: number;
  name: string;
  sample_count: number;
}

export interface FeedbackRequest {
  drawing_id: number;
  corrected_label: string;
  session_id: string;
}
