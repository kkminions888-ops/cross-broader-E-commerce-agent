import { useEffect, useState } from "react";

import { getCandidates, patchCandidates } from "../api/research";
import type { CandidateListResponse, CandidateProduct, CandidateUpdate } from "../types/research";

export function useCandidates(jobId: string | null, enabled: boolean) {
  const [data, setData] = useState<CandidateListResponse | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [isSaving, setIsSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!jobId || !enabled) {
      return;
    }

    let cancelled = false;

    const load = async () => {
      setIsLoading(true);
      try {
        const response = await getCandidates(jobId);
        if (!cancelled) {
          setData(response);
          setError(null);
        }
      } catch (loadError) {
        if (!cancelled) {
          setError(loadError instanceof Error ? loadError.message : "Unknown candidates error.");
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
  }, [enabled, jobId]);

  const saveCandidate = async (candidate: CandidateProduct) => {
    if (!jobId) {
      return;
    }
    setIsSaving(true);
    try {
      const updates: CandidateUpdate[] = [
        {
          id: candidate.id,
          included: candidate.included,
          user_note: candidate.user_note ?? "",
          manual_tags: candidate.manual_tags,
        },
      ];
      const updated = await patchCandidates(jobId, updates);
      setData(updated);
      setError(null);
    } catch (saveError) {
      setError(saveError instanceof Error ? saveError.message : "Unknown save error.");
    } finally {
      setIsSaving(false);
    }
  };

  return { data, isLoading, isSaving, error, saveCandidate };
}
