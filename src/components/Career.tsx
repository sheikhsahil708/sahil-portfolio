import "./styles/Career.css";

const Career = () => {
  return (
    <div className="career-section section-container">
      <div className="career-container">
        <h2>
          My career <span>&</span>
          <br /> experience
        </h2>
        <div className="career-info">
          <div className="career-timeline">
            <div className="career-dot"></div>
          </div>
          <div className="career-info-box">
            <div className="career-info-in">
              <div className="career-role">
                <h4>Senior Project Lead</h4>
                <h5>Collage Campus</h5>
              </div>
              <h3>2024</h3>
            </div>
            <p>
            Led the frontend development and UI framework for our college’s best e-commerce mini project.
            </p>
          </div>
          <div className="career-info-box">
            <div className="career-info-in">
              <div className="career-role">
                <h4>Fronted Developer</h4>
                <h5>GitHub</h5>
              </div>
              <h3>2025</h3>
            </div>
            <p>
            Built 5+ responsive web applications with clean UI including e-commerce, biodata generator, and currency 
            converter using React, Next.js, Node.js, and modern UI libraries.
            </p>
          </div>
          <div className="career-info-box">
            <div className="career-info-in">
              <div className="career-role">
                <h4>DSA with C++</h4>
                <h5>LeetCode,GeeksForGeeks</h5>
              </div>
              <h3>NOW</h3>
            </div>
            <p>
            Computer Science Engineering student focused on building strong problem-solving skills through DSA in C++ while sharing educational coding content on social media.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Career;
