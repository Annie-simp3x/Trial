import React, { useState, useEffect } from 'react';
import { GraphQLClient, gql } from 'graphql-request';

const client = new GraphQLClient('http://localhost:8000/graphql');

// Types
interface Activity {
  activityId: string;
  userId: string;
  date: string;
  category: string;
  subCategory?: string;
  duration: number;
  intensity: 'low' | 'medium' | 'high';
  moodScore: number;
  notes?: string;
}

interface Gamification {
  xpPoints: number;
  streakCount: number;
  badges: string[];
}

export default function App() {
  const [activities, setActivities] = useState<Activity[]>([]);
  const [gamification, setGamification] = useState<Gamification | null>(null);
  const [input, setInput] = useState('');
  const [chatLog, setChatLog] = useState<string[]>([]);

  // Simulate user ID
  const userId = 'user-1';

  // Load data on mount
  useEffect(() => {
    fetchData();
  }, []);

  async function fetchData() {
    // Fetch activities
    const query = gql`
      query GetUserData($userId: ID!) {
        activities(userId: $userId) {
          activityId
          date
          category
          subCategory
          duration
          intensity
          moodScore
          notes
        }
        gamification(userId: $userId) {
          xpPoints
          streakCount
          badges
        }
      }
    `;
    const data = await client.request(query, { userId });
    setActivities(data.activities);
    setGamification(data.gamification);
  }

  async function logActivity(text: string) {
    // In the MVP, we simulate parsing the input
    // For the real AI assistant, this will be integrated later

    // Very basic parse rules for demo
    const newActivity = {
      userId,
      date: new Date().toISOString().split('T')[0],
      category: 'Fitness', // hardcoded demo
      subCategory: 'Running',
      duration: 30,
      intensity: 'medium' as const,
      moodScore: 4,
      notes: text,
    };

    const mutation = gql`
      mutation LogActivity($input: ActivityInput!) {
        logActivity(input: $input) {
          activityId
        }
      }
    `;

    await client.request(mutation, { input: newActivity });
    setChatLog(prev => [...prev, `You: ${text}`, `System: Activity logged!`]);
    await fetchData();
  }

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim()) return;
    logActivity(input.trim());
    setInput('');
  };

  return (
    <div style={{ maxWidth: 600, margin: 'auto', fontFamily: 'Arial, sans-serif' }}>
      <h1>PulsePlay Activity Tracker</h1>

      <div
        style={{
          border: '1px solid #ccc',
          borderRadius: 8,
          padding: 10,
          height: 300,
          overflowY: 'scroll',
          backgroundColor: '#f9f9f9',
        }}
      >
        {chatLog.length === 0 ? (
          <p style={{ color: '#666' }}>Type your activity below and press Enter.</p>
        ) : (
          chatLog.map((msg, idx) => <p key={idx}>{msg}</p>)
        )}
      </div>

      <form onSubmit={handleSubmit} style={{ marginTop: 10, display: 'flex' }}>
        <input
          type="text"
          value={input}
          onChange={e => setInput(e.target.value)}
          placeholder="What did you do today?"
          style={{ flexGrow: 1, padding: 8, fontSize: 16 }}
        />
        <button type="submit" style={{ padding: '8px 16px', marginLeft: 8 }}>
          Log
        </button>
      </form>

      <section style={{ marginTop: 30 }}>
        <h2>Your Gamification Stats</h2>
        {gamification ? (
          <ul>
            <li>XP Points: {gamification.xpPoints}</li>
            <li>Streak Count: {gamification.streakCount}</li>
            <li>Badges: {gamification.badges.length > 0 ? gamification.badges.join(', ') : 'None'}</li>
          </ul>
        ) : (
          <p>Loading gamification data...</p>
        )}
      </section>

      <section style={{ marginTop: 30 }}>
        <h2>Your Recent Activities</h2>
        {activities.length > 0 ? (
          <ul>
            {activities.map(act => (
              <li key={act.activityId}>
                <strong>{act.category} - {act.subCategory}</strong>: {act.duration} mins, Mood: {act.moodScore}
                {act.notes && <em> ({act.notes})</em>}
              </li>
            ))}
          </ul>
        ) : (
          <p>No activities logged yet.</p>
        )}
      </section>
    </div>
  );
}
