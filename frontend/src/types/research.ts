export type TraceStep = {
  step_index: number;
  action_name: string;
  status: string;
  observation_summary: string | null;
};

export type ResearchJobStatusResponse = {
  job_id: string;
  status: string;
  trace_steps: TraceStep[];
};

export type CandidateProduct = {
  id: string;
  platform: string;
  url: string;
  title: string;
  price: number | null;
  currency: string | null;
  rating: number | null;
  review_count: number | null;
  image_url: string | null;
  description: string | null;
  included: boolean;
  user_note: string | null;
  manual_tags: string[];
};

export type CandidateListResponse = {
  job_id: string;
  candidates: CandidateProduct[];
};

export type CandidateUpdate = {
  id: string;
  included?: boolean;
  user_note?: string;
  manual_tags?: string[];
};
