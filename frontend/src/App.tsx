import { Navigate, Route, Routes } from "react-router-dom";

import { CandidatesPage } from "./pages/CandidatesPage";


function App() {
  return (
    <Routes>
      <Route path="/" element={<Navigate to="/candidates" replace />} />
      <Route path="/candidates" element={<CandidatesPage />} />
    </Routes>
  );
}

export default App;
