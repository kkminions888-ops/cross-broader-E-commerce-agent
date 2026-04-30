import { Navigate, Route, Routes } from "react-router-dom";

import { CandidatesPage } from "./pages/CandidatesPage";
import { ReportPage } from "./pages/ReportPage";


function App() {
  return (
    <Routes>
      <Route path="/" element={<Navigate to="/candidates" replace />} />
      <Route path="/candidates" element={<CandidatesPage />} />
      <Route path="/report/:jobId" element={<ReportPage />} />
    </Routes>
  );
}

export default App;
