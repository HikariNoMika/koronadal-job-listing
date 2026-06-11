import { useEffect, useState } from "react";
import api from "../services/api";  // make sure this import is here

function JobList() {
  const [jobs, setJobs] = useState([]);

  useEffect(() => {
    api.get("/jobs")
      .then(response => {
        setJobs(response.data);   // update state with backend data
      })
      .catch(error => {
        console.error("Error fetching jobs:", error);
      });
  }, []); // empty dependency array so it runs once

  return (
    <div>
      <h2>Available Jobs Page</h2>
      <ul>
        {jobs.map(job => (
          <li key={job.id}>{job.title}</li>
        ))}
      </ul>
    </div>
  );
}

export default JobList;
