import { useEffect, useState } from "react";

import { getResearchJobStatus } from "../api/research";
import type { ResearchJobStatusResponse } from "../types/research";

export function useResearchJob(jobId: string | null) {
  const [data, setData] = useState<ResearchJobStatusResponse | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!jobId) {
      return;
    }

    let cancelled = false;
    let timeoutId: number | undefined;

    const poll = async () => {
      setIsLoading(true);
      try {
        const status = await getResearchJobStatus(jobId);
        if (cancelled) {
          return;
        }
        setData(status);
        setError(null);
        if (status.status !== "waiting_candidate_confirmation") {
          timeoutId = window.setTimeout(poll, 800);
        }
      } catch (pollError) {
        if (!cancelled) {
          setError(pollError instanceof Error ? pollError.message : "Unknown polling error.");
        }
      } finally {
        if (!cancelled) {
          setIsLoading(false);
        }
      }
    };

    poll();

    return () => {
      cancelled = true;
      if (timeoutId) {
        window.clearTimeout(timeoutId);
      }
    };
  }, [jobId]);

  return { data, isLoading, error };
}
