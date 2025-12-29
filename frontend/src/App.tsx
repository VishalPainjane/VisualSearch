import { Container, Typography, Box } from '@mui/material';
import Home from './pages/Home';

function App() {
  return (
    <Container maxWidth="lg">
      <Box sx={{ my: 4 }}>
        <Typography variant="h3" component="h1" gutterBottom align="center">
          Semantic Video Search
        </Typography>
        <Home />
      </Box>
    </Container>
  );
}

export default App;
