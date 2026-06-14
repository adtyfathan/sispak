import { BrowserRouter, Route, Routes } from "react-router-dom";

import { DiagnosisPage } from "./pages/DiagnosisPage";
import { HomePage } from "./pages/HomePage";

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/diagnosa" element={<DiagnosisPage />} />
      </Routes>
    </BrowserRouter>
  );
}