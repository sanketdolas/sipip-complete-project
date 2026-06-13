import React from 'react';
import ProjectsList from '../components/ProjectsList';

export default function ProjectsPage() {
  return (
    <div className="page-container">
      <ProjectsList onSelectProject={() => {}} />
    </div>
  );
}
