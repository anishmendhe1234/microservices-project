
pipeline {
    agent any

    stages {

        stage('Git Checkout') {
            steps {
                git branch: 'master',
                    url: 'https://github.com/anishmendhe1234/microservices-project.git'
            }
        }

        stage('Build Backend') {
            steps {
                sh 'docker build -t micro-backend:v1 ./backend'
            }
        }

        stage('Build Frontend') {
            steps {
                sh 'docker build -t micro-frontend:v2 ./frontend'
            }
        }

        stage('Test') {
            steps {
                sh 'docker images'
            }
        }
    }
}

