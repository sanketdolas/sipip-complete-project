import React, { useState, useEffect } from 'react';
import {
  View,
  Text,
  StyleSheet,
  ScrollView,
  TouchableOpacity,
  ActivityIndicator,
  RefreshControl,
} from 'react-native';
import { getProjects, getTasks } from '../api/client';

export default function DashboardScreen() {
  const [projects, setProjects] = useState([]);
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  useEffect(() => {
    fetchData();
    // Auto-refresh every 5 seconds
    const interval = setInterval(fetchData, 5000);
    return () => clearInterval(interval);
  }, []);

  const fetchData = async () => {
    try {
      const [projectsRes, tasksRes] = await Promise.all([
        getProjects(),
        getTasks(),
      ]);
      setProjects(projectsRes.data.results || []);
      setTasks(tasksRes.data.results || []);
    } catch (error) {
      console.error('Failed to fetch data:', error);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  const onRefresh = () => {
    setRefreshing(true);
    fetchData();
  };

  const getStatusColor = (status) => {
    const colors = {
      planning: '#FFA500',
      active: '#4CAF50',
      on_hold: '#FF9800',
      completed: '#2196F3',
      cancelled: '#F44336',
    };
    return colors[status] || '#999';
  };

  if (loading) {
    return (
      <View style={styles.centerContainer}>
        <ActivityIndicator size="large" color="#667eea" />
        <Text style={styles.loadingText}>Loading...</Text>
      </View>
    );
  }

  return (
    <ScrollView
      style={styles.container}
      refreshControl={<RefreshControl refreshing={refreshing} onRefresh={onRefresh} />}
    >
      <View style={styles.header}>
        <Text style={styles.headerTitle}>📊 Dashboard</Text>
      </View>

      {/* Projects Summary */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>📋 Projects ({projects.length})</Text>
        {projects.slice(0, 3).map((project) => (
          <View key={project.id} style={styles.card}>
            <View style={styles.cardHeader}>
              <Text style={styles.cardTitle}>{project.name}</Text>
              <View
                style={[
                  styles.badge,
                  { backgroundColor: getStatusColor(project.status) },
                ]}
              >
                <Text style={styles.badgeText}>{project.status.toUpperCase()}</Text>
              </View>
            </View>
            <Text style={styles.cardSubtitle}>{project.description}</Text>
            <View style={styles.cardDetails}>
              <Text style={styles.detailText}>💰 ${project.budget}</Text>
              <Text style={styles.detailText}>⏱️ {project.progress}%</Text>
            </View>
            <View style={styles.progressBar}>
              <View
                style={[
                  styles.progressFill,
                  { width: `${project.progress}%` },
                ]}
              />
            </View>
          </View>
        ))}
        {projects.length === 0 && (
          <Text style={styles.emptyText}>No projects found</Text>
        )}
      </View>

      {/* Tasks Summary */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>✓ Tasks ({tasks.length})</Text>
        {tasks.slice(0, 3).map((task) => (
          <View key={task.id} style={styles.card}>
            <View style={styles.cardHeader}>
              <Text style={styles.cardTitle}>{task.title}</Text>
              <View style={[styles.badge, { backgroundColor: '#667eea' }]}>
                <Text style={styles.badgeText}>{task.status}</Text>
              </View>
            </View>
            <View style={styles.cardDetails}>
              <Text style={styles.detailText}>🎯 {task.priority}</Text>
              <Text style={styles.detailText}>⏱️ {task.progress}%</Text>
            </View>
            <View style={styles.progressBar}>
              <View
                style={[
                  styles.progressFill,
                  { width: `${task.progress}%` },
                ]}
              />
            </View>
          </View>
        ))}
        {tasks.length === 0 && (
          <Text style={styles.emptyText}>No tasks found</Text>
        )}
      </View>

      <View style={styles.footer}>
        <Text style={styles.footerText}>💡 Pull to refresh</Text>
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#f5f5f5',
  },
  centerContainer: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
  loadingText: {
    marginTop: 10,
    color: '#667eea',
    fontSize: 16,
  },
  header: {
    backgroundColor: '#667eea',
    padding: 20,
    paddingTop: 40,
  },
  headerTitle: {
    fontSize: 28,
    fontWeight: 'bold',
    color: '#fff',
  },
  section: {
    padding: 15,
  },
  sectionTitle: {
    fontSize: 18,
    fontWeight: '600',
    color: '#333',
    marginBottom: 10,
  },
  card: {
    backgroundColor: '#fff',
    borderRadius: 10,
    padding: 15,
    marginBottom: 10,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 1 },
    shadowOpacity: 0.1,
    shadowRadius: 2,
    elevation: 2,
  },
  cardHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 10,
  },
  cardTitle: {
    fontSize: 16,
    fontWeight: '600',
    color: '#333',
    flex: 1,
  },
  badge: {
    paddingHorizontal: 10,
    paddingVertical: 5,
    borderRadius: 15,
  },
  badgeText: {
    color: '#fff',
    fontSize: 11,
    fontWeight: '600',
  },
  cardSubtitle: {
    fontSize: 13,
    color: '#666',
    marginBottom: 8,
  },
  cardDetails: {
    flexDirection: 'row',
    gap: 15,
    marginBottom: 8,
  },
  detailText: {
    fontSize: 12,
    color: '#999',
  },
  progressBar: {
    height: 6,
    backgroundColor: '#e0e0e0',
    borderRadius: 3,
    overflow: 'hidden',
  },
  progressFill: {
    height: '100%',
    backgroundColor: '#667eea',
  },
  emptyText: {
    textAlign: 'center',
    color: '#999',
    paddingVertical: 20,
  },
  footer: {
    padding: 20,
    alignItems: 'center',
  },
  footerText: {
    color: '#999',
    fontSize: 12,
  },
});
