import { gql } from '@apollo/client';

// Weekly activity summary for the authenticated user
export const GET_WEEKLY_ACTIVITY_SUMMARY = gql`
  query GetWeeklySummary($userId: ID!) {
    weeklySummary(userId: $userId) {
      day
      totalDuration
      moodAverage
      activityCount
    }
  }
`;

// Category distribution for the authenticated user (or team if needed)
export const GET_CATEGORY_DISTRIBUTION = gql`
  query GetCategoryDistribution($userId: ID!) {
    categoryDistribution(userId: $userId) {
      category
      count
    }
  }
`;

// Mood vs activity correlation data
export const GET_MOOD_VS_ACTIVITY = gql`
  query GetMoodVsActivity($userId: ID!) {
    moodVsActivity(userId: $userId) {
      day
      mood
      duration
    }
  }
`;

// Team engagement data for manager view
export const GET_TEAM_ENGAGEMENT = gql`
  query GetTeamEngagement($teamId: ID!) {
    teamEngagement(teamId: $teamId) {
      memberName
      engagementScore
      weeklyActiveMinutes
    }
  }
`;

// User streak and badges data
export const GET_STREAK_AND_BADGES = gql`
  query GetStreakAndBadges($userId: ID!) {
    userStreak(userId: $userId) {
      streakCount
      badges
    }
  }
`;
