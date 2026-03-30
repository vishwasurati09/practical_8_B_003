pipeline {
    agent any

    stages {
        stage('Build & Deploy') {
            steps {
                script {
                    // Clean up old containers to avoid conflicts
                    sh "docker stop my-web-app || true"
                    sh "docker rm my-web-app || true"
                    
                    // Run Nginx and mount your repo code
                    sh "docker run -d -p 8081:80 --name my-web-app -v ${WORKSPACE}:/usr/share/nginx/html nginx:latest"
                }
            }
        }
    }
}
