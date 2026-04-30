import { FormEvent, useState } from "react";
import { useNavigate } from "react-router-dom";

import { generateReport, startResearchJob } from "../api/research";
import { CandidateTable } from "../components/CandidateTable";
import { useCandidates } from "../hooks/useCandidates";
import { useResearchJob } from "../hooks/useResearchJob";

export function CandidatesPage() {
  const navigate = useNavigate();
  const [query, setQuery] = useState("toddler boys pants");
  const [jobId, setJobId] = useState<string | null>(null);
  const [submitError, setSubmitError] = useState<string | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isGeneratingReport, setIsGeneratingReport] = useState(false);

  const { data: jobStatus, isLoading: statusLoading, error: statusError } = useResearchJob(jobId);
  const candidatesReady = jobStatus?.status === "waiting_candidate_confirmation";
  const {
    data: candidatesData,
    isLoading: candidatesLoading,
    isSaving,
    error: candidatesError,
    saveCandidate,
  } = useCandidates(jobId, Boolean(candidatesReady));

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setIsSubmitting(true);
    try {
      const created = await startResearchJob({
        user_query: query,
        target_market: "US",
      });
      setJobId(created.job_id);
      setSubmitError(null);
    } catch (error) {
      setSubmitError(error instanceof Error ? error.message : "Failed to start research job.");
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleGenerateReport = async () => {
    if (!jobId) {
      return;
    }
    setIsGeneratingReport(true);
    try {
      await generateReport(jobId);
      navigate(`/report/${jobId}`);
    } catch (error) {
      setSubmitError(error instanceof Error ? error.message : "Failed to generate report.");
    } finally {
      setIsGeneratingReport(false);
    }
  };

  return (
    <main className="app-shell">
      <section className="app-hero">
        <p className="eyebrow">Phase 04 Candidate Workflow</p>
        <h1>Candidate Table Demo</h1>
        <p className="lead">
          This phase keeps the data source mocked, but the table, APIs, and persistence are real.
          Start a research job, wait for the mock agent to finish, then edit candidates and save them.
        </p>
      </section>

      <section className="workspace-grid">
        <form className="control-panel" onSubmit={handleSubmit}>
          <h2>Start Research Job</h2>
          <label>
            <span>Product direction</span>
            <input value={query} onChange={(event) => setQuery(event.target.value)} />
          </label>
          <button type="submit" disabled={isSubmitting}>
            {isSubmitting ? "Starting..." : "Run Mock Research"}
          </button>
          {submitError ? <p className="error-text">{submitError}</p> : null}
          {jobId ? <p className="status-chip">Job ID: {jobId}</p> : null}
        </form>

        <section className="status-panel">
          <h2>Research Status</h2>
          {!jobId ? <p>Start a research job to see live status and candidates.</p> : null}
          {jobId ? (
            <>
              <p className="status-chip">Current status: {jobStatus?.status ?? "loading"}</p>
              {statusLoading ? <p>Polling job status...</p> : null}
              {statusError ? <p className="error-text">{statusError}</p> : null}
              <div className="trace-list">
                {(jobStatus?.trace_steps ?? []).map((step) => (
                  <article key={`${step.step_index}-${step.action_name}`} className="trace-item">
                    <strong>{step.step_index}. {step.action_name}</strong>
                    <p>{step.observation_summary}</p>
                  </article>
                ))}
              </div>
            </>
          ) : null}
        </section>
      </section>

      <section className="candidate-section">
        <div className="section-header">
          <div>
            <p className="eyebrow">Demo Mock Dataset</p>
            <h2>Candidate Review Table</h2>
          </div>
          {candidatesReady ? <span className="status-chip">Ready for confirmation</span> : null}
        </div>

        {!jobId ? <p>Candidate table will appear after you start a research job.</p> : null}
        {jobId && !candidatesReady ? <p>Waiting for mock Research Agent to finish...</p> : null}
        {candidatesLoading ? <p>Loading candidates...</p> : null}
        {candidatesError ? <p className="error-text">{candidatesError}</p> : null}
        {candidatesData?.candidates ? (
          <>
            <div className="report-cta">
              <button type="button" onClick={handleGenerateReport} disabled={isGeneratingReport}>
                {isGeneratingReport ? "Generating report..." : "Generate report draft"}
              </button>
            </div>
            <CandidateTable
              candidates={candidatesData.candidates}
              isSaving={isSaving}
              onSave={saveCandidate}
            />
          </>
        ) : null}
      </section>
    </main>
  );
}
