import { useEffect, useState } from "react";

import { getReport } from "../api/research";
import type { ResearchReportResponse } from "../types/research";

export function useReport(jobId: string | undefined) {
  const [data, setData] = useState<ResearchReportResponse | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!jobId) {
      return;
    }

    let cancelled = false;

    const load = async () => {
      setIsLoading(true);
      try {
        const response = await getReport(jobId);
        if (!cancelled) {
          setData(response);
          setError(null);
        }
      } catch (loadError) {
        if (!cancelled) {
          setError(loadError instanceof Error ? loadError.message : "Unknown report error.");
        }
      } finally {
        if (!cancelled) {
          setIsLoading(false);
        }
      }
    };

    load();

    return () => {
      cancelled = true;
    };
  }, [jobId]);

  return { data, isLoading, error };
}
