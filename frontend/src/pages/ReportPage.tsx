import { Link, useParams } from "react-router-dom";

import { useReport } from "../hooks/useReport";

export function ReportPage() {
  const { jobId } = useParams<{ jobId: string }>();
  const { data, isLoading, error } = useReport(jobId);

  return (
    <main className="app-shell">
      <section className="app-hero">
        <p className="eyebrow">Phase 05 Report Workflow</p>
        <h1>Research Report Draft</h1>
        <p className="lead">
          This phase keeps the data source mocked, but the report generation flow, persistence, and
          API readback are real.
        </p>
        <div className="report-nav">
          <Link className="secondary-link" to="/candidates">
            Back to candidate review
          </Link>
          {jobId ? <span className="status-chip">Job ID: {jobId}</span> : null}
        </div>
      </section>

      <section className="report-shell">
        {isLoading ? <p>Loading report draft...</p> : null}
        {error ? <p className="error-text">{error}</p> : null}

        {data ? (
          <div className="report-grid">
            <article className="report-card">
              <p className="eyebrow">Status</p>
              <h2>{data.report_status}</h2>
              <p>
                Query: <strong>{data.query}</strong>
              </p>
              <p>Confirmed candidates: {data.confirmed_candidate_count}</p>
            </article>

            <article className="report-card">
              <p className="eyebrow">Summary</p>
              <ul className="report-list">
                {data.summary_points.map((point) => (
                  <li key={point}>{point}</li>
                ))}
              </ul>
            </article>

            <article className="report-card">
              <p className="eyebrow">Owner Signals</p>
              <ul className="report-list">
                {data.owner_signals.map((signal) => (
                  <li key={signal}>{signal}</li>
                ))}
              </ul>
            </article>

            <article className="report-card">
              <p className="eyebrow">Risk Flags</p>
              <ul className="report-list">
                {data.risk_flags.map((risk) => (
                  <li key={risk}>{risk}</li>
                ))}
              </ul>
            </article>

            <article className="report-card report-span">
              <p className="eyebrow">Hero Products</p>
              <div className="hero-products">
                {data.hero_products.map((product) => (
                  <div key={product.id} className="hero-product-card">
                    <h3>{product.title}</h3>
                    <p>{product.platform}</p>
                    <p>
                      {product.price ? `${product.currency ?? "USD"} ${product.price.toFixed(2)}` : "No price"}
                    </p>
                    <p>{product.note ?? "No owner note"}</p>
                  </div>
                ))}
              </div>
            </article>
          </div>
        ) : null}
      </section>
    </main>
  );
}
