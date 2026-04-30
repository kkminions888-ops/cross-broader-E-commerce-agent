import type { CandidateProduct } from "../types/research";

type CandidateTableProps = {
  candidates: CandidateProduct[];
  isSaving: boolean;
  onSave: (candidate: CandidateProduct) => void;
};

export function CandidateTable({ candidates, isSaving, onSave }: CandidateTableProps) {
  return (
    <div className="candidate-table">
      {candidates.map((candidate) => (
        <CandidateRow
          key={candidate.id}
          candidate={candidate}
          isSaving={isSaving}
          onSave={onSave}
        />
      ))}
    </div>
  );
}

type CandidateRowProps = {
  candidate: CandidateProduct;
  isSaving: boolean;
  onSave: (candidate: CandidateProduct) => void;
};

function CandidateRow({ candidate, isSaving, onSave }: CandidateRowProps) {
  return (
    <article className="candidate-card">
      <div className="candidate-topline">
        <label className="candidate-check">
          <input
            type="checkbox"
            checked={candidate.included}
            onChange={(event) =>
              onSave({
                ...candidate,
                included: event.target.checked,
              })
            }
          />
          <span>{candidate.included ? "Included" : "Excluded"}</span>
        </label>
        <span className="candidate-platform">{candidate.platform}</span>
      </div>

      <h3>{candidate.title}</h3>
      <p className="candidate-meta">
        {candidate.price ? `${candidate.currency ?? "USD"} ${candidate.price.toFixed(2)}` : "No price"} ·
        Rating {candidate.rating ?? "N/A"} · Reviews {candidate.review_count ?? "N/A"}
      </p>
      <p className="candidate-description">{candidate.description ?? "No description yet."}</p>
      <a href={candidate.url} target="_blank" rel="noreferrer" className="candidate-link">
        View source
      </a>

      <div className="candidate-editor">
        <label>
          <span>Owner note</span>
          <textarea
            defaultValue={candidate.user_note ?? ""}
            rows={3}
            onBlur={(event) =>
              onSave({
                ...candidate,
                user_note: event.target.value,
              })
            }
          />
        </label>
        <label>
          <span>Manual tags</span>
          <input
            defaultValue={candidate.manual_tags.join(", ")}
            onBlur={(event) =>
              onSave({
                ...candidate,
                manual_tags: event.target.value
                  .split(",")
                  .map((tag) => tag.trim())
                  .filter(Boolean),
              })
            }
          />
        </label>
      </div>

      {isSaving ? <p className="candidate-saving">Saving latest change...</p> : null}
    </article>
  );
}
