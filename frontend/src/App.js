import React, { useState } from 'react';
import axios from 'axios';

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);

  const handleUpload = async () => {
    if (!file) return;
    const formData = new FormData();
    formData.append('file', file);
    try {
      const response = await axios.post('http://127.0.0.1:8000/detect-violence/', formData);
      setResult(response.data.violence_label);
    } catch (error) {
      console.error(error);
      setResult('Error detecting violence.');
    }
  };

  return (
    <div>
      <h1>Violence Detection</h1>
      <input type="file" onChange={(e) => setFile(e.target.files[0])}/>
      <button onClick={handleUpload}>Detect</button>
      {result && <p>Detected label: {result}</p>}
    </div>
  );
}

export default App;