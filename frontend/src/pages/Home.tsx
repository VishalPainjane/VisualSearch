import React, { useState } from 'react';
import { Box, Typography } from '@mui/material';
import Upload from '../components/Upload';
import SearchBar from '../components/SearchBar';
import Results from '../components/Results';
import axios from 'axios';

interface SearchResultItem {
  start: number;
  end: number;
  score: number;
  type: 'visual' | 'audio';
}

const Home: React.FC = () => {
  const [videoId, setVideoId] = useState<string | null>(null);
  const [results, setResults] = useState<SearchResultItem[]>([]);
  const [searching, setSearching] = useState(false);

  const handleUploadSuccess = (id: string) => {
    setVideoId(id);
    setResults([]);
  };

  const handleSearch = async (query: string) => {
    if (!videoId) return;
    
    setSearching(true);
    try {
      const response = await axios.post('/api/v1/search', {
        query,
        video_id: videoId
      });
      setResults(response.data.results);
    } catch (error) {
      console.error("Search failed", error);
    } finally {
      setSearching(false);
    }
  };

  return (
    <Box>
      <Upload onUploadSuccess={handleUploadSuccess} />
      
      {videoId && (
        <>
          <Typography color="success.main" sx={{ mt: 2, textAlign: 'center' }}>
            Video processed successfully! You can now search.
          </Typography>
          <SearchBar onSearch={handleSearch} />
          {searching ? (
             <Typography sx={{ mt: 4, textAlign: 'center' }}>Searching...</Typography>
          ) : (
             <Results results={results} />
          )}
        </>
      )}
    </Box>
  );
};

export default Home;
