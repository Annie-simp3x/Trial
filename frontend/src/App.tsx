import React from 'react';
import { ApolloProvider } from '@apollo/client';
import client from './apolloClient';
import { ActivityLogger } from './components/ActivityLogger';

function App() {
  return (
    <ApolloProvider client={client}>
      <div>
        <h1>PulsePlay</h1>
        <ActivityLogger />
      </div>
    </ApolloProvider>
  );
}

export default App;
