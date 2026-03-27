import React, { useState } from 'react';
import { gql, useMutation } from '@apollo/client';

const LOG_ACTIVITY = gql`
  mutation LogActivity($input: ActivityInput!) {
    logActivity(input: $input) {
      activityId
      category
      duration
      moodScore
    }
  }
`;

const templates = [
  { label: 'Gym', category: 'Fitness' },
  { label: 'Reading', category: 'Learning' },
  { label: 'Gaming', category: 'Leisure' },
  { label: 'Volunteering', category: 'Social' },
];

export function ActivityLogger() {
  const [logActivity] = useMutation(LOG_ACTIVITY);

  const [inputText, setInputText] = useState('');
  const [activityData, setActivityData] = useState(null);
  const [error, setError] = useState(null);

  const handleTemplateClick = (template) => {
    setInputText(template.label);
    setActivityData({
      category: template.category,
      duration: 30,
      intensity: 'medium',
      moodScore: 3,
      timeOfDay: 'Afternoon',
    });
  };

  const handleSubmit = async () => {
    if (!inputText) return;
    try {
      // Quick mock parsing input text to extract dummy structured data
      const input = {
        name: inputText,
        category: activityData?.category || 'Leisure',
        duration: activityData?.duration || 20,
        intensity: activityData?.intensity || 'medium',
        moodScore: activityData?.moodScore || 3,
        timeOfDay: activityData?.timeOfDay || 'Morning',
        notes: '',
      };
      const { data } = await logActivity({ variables: { input } });
      setInputText('');
      setActivityData(null);
      setError(null);
      alert('Activity logged!');
    } catch (e) {
      setError('Failed to log activity.');
    }
  };

  return (
    <div>
      <h2>Log Your Activity</h2>
      <div>
        <input
          type="text"
          value={inputText}
          onChange={(e) => setInputText(e.target.value)}
          placeholder="What did you do today?"
        />
        <button onClick={handleSubmit}>Log</button>
      </div>
      <div>
        <h4>Templates</h4>
        {templates.map((t) => (
          <button key={t.label} onClick={() => handleTemplateClick(t)}>{t.label}</button>
        ))}
      </div>
      {error && <div style={{ color: 'red' }}>{error}</div>}
    </div>
  );
}
