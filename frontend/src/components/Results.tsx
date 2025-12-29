import React from 'react';
import { Card, CardContent, Typography, Grid, Chip, Box } from '@mui/material';

interface SearchResultItem {
  start: number;
  end: number;
  score: number;
  type: 'visual' | 'audio';
}

interface ResultsProps {
  results: SearchResultItem[];
}

const formatTime = (seconds: number) => {
  const mins = Math.floor(seconds / 60);
  const secs = Math.floor(seconds % 60);
  return `${mins}:${secs.toString().padStart(2, '0')}`;
};

const Results: React.FC<ResultsProps> = ({ results }) => {
  if (results.length === 0) return null;

  return (
    <Box sx={{ mt: 4 }}>
      <Typography variant="h5" gutterBottom>
        Search Results
      </Typography>
      <Grid container spacing={2}>
        {results.map((result, index) => (
          <Grid item xs={12} sm={6} md={4} key={index}>
            <Card variant="outlined">
              <CardContent>
                <Typography variant="h6" component="div">
                  {formatTime(result.start)} - {formatTime(result.end)}
                </Typography>
                <Box sx={{ mt: 1, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                  <Chip 
                    label={result.type.toUpperCase()} 
                    color={result.type === 'visual' ? 'primary' : 'secondary'} 
                    size="small" 
                  />
                  <Typography color="text.secondary" variant="body2">
                    Score: {result.score.toFixed(2)}
                  </Typography>
                </Box>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Box>
  );
};

export default Results;