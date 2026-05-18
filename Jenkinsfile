pipeline {
    agent any

    stages {

        stage('Clone Repository') {
            steps {
                echo 'Cloning source code...'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image...'

                sh 'docker build -t flask-cicd:v1 ./app'
            }
        }

    }
}
