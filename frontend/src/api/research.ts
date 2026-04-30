import type {
  CandidateListResponse,
  ResearchReportResponse,
  CandidateUpdate,
  ResearchJobStatusResponse,
} from "../types/research";

const API_BASE_URL = "http://127.0.0.1:8000";

export async function startResearchJob(input: {
  user_query: string;
  target_market: string;
}): Promise<{ job_id: string; status: string }> {
  const response = await fetch(`${API_BASE_URL}/research/start`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(input),
  });

  if (!response.ok) {
    throw new Error("Failed to create research job.");
  }

  return response.json();
}

export async function getResearchJobStatus(jobId: string): Promise<ResearchJobStatusResponse> {
  const response = await fetch(`${API_BASE_URL}/research/${jobId}/status`);
  if (!response.ok) {
    throw new Error("Failed to fetch research job status.");
  }
  return response.json();
}

export async function getCandidates(jobId: string): Promise<CandidateListResponse> {
  const response = await fetch(`${API_BASE_URL}/research/${jobId}/candidates`);
  if (!response.ok) {
    throw new Error("Failed to fetch candidate table.");
  }
  return response.json();
}

export async function patchCandidates(
  jobId: string,
  updates: CandidateUpdate[],
): Promise<CandidateListResponse> {
  const response = await fetch(`${API_BASE_URL}/research/${jobId}/candidates`, {
    method: "PATCH",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ updates }),
  });
  if (!response.ok) {
    throw new Error("Failed to update candidates.");
  }
  return response.json();
}

export async function generateReport(jobId: string): Promise<ResearchReportResponse> {
  const response = await fetch(`${API_BASE_URL}/research/${jobId}/report`, {
    method: "POST",
  });
  if (!response.ok) {
    throw new Error("Failed to generate research report.");
  }
  return response.json();
}

export async function getReport(jobId: string): Promise<ResearchReportResponse> {
  const response = await fetch(`${API_BASE_URL}/research/${jobId}/report`);
  if (!response.ok) {
    throw new Error("Failed to fetch research report.");
  }
  return response.json();
}
