import React, { useState, useEffect } from 'react';

interface Notification {
  id: number;
  type: 'reminder' | 'streak' | 'challenge';
  message: string;
  read: boolean;
}

const initialNotifications: Notification[] = [
  {
    id: 1,
    type: 'reminder',
    message: 'Don\'t forget to log your activities today!',
    read: false,
  },
  {
    id: 2,
    type: 'streak',
    message: 'You\'re on a 5-day streak! Keep it up!',
    read: false,
  },
  {
    id: 3,
    type: 'challenge',
    message: 'New Challenge: Move 150 minutes this week!',
    read: false,
  },
];

export const Notifications: React.FC = () => {
  const [notifications, setNotifications] = useState<Notification[]>(initialNotifications);

  const markAsRead = (id: number) => {
    setNotifications(notifications.map(n => n.id === id ? { ...n, read: true } : n));
  };

  useEffect(() => {
    const interval = setInterval(() => {
      // Placeholder for refreshing notifications periodically
    }, 60000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="notifications-container" style={{ position: 'fixed', top: 10, right: 10, width: 300, zIndex: 2000 }}>
      {notifications.filter(n => !n.read).map(n => (
        <div key={n.id} style={{ backgroundColor: '#fff', border: '1px solid #ccc', padding: '10px', marginBottom: 10, borderRadius: 4, boxShadow: '0 2px 6px rgba(0,0,0,0.1)' }}>
          <strong>{n.type.charAt(0).toUpperCase() + n.type.slice(1)}:</strong> {n.message}
          <button onClick={() => markAsRead(n.id)} style={{ float: 'right', border: 'none', background: 'none', cursor: 'pointer' }}>&times;</button>
        </div>
      ))}
      {notifications.every(n => n.read) && <div style={{ padding: 10, backgroundColor: '#eef', borderRadius: 4, textAlign: 'center' }}>All caught up!</div>}
    </div>
  );
};
