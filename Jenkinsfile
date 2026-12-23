pipeline {
    agent { label 'linux' }

    environment {
        IMAGE_NAME = "jenkins-cicd-demo"
        IMAGE_TAG  = "v1.${BUILD_NUMBER}"
    }

    stages {
        stage('Checkout Code') {
            steps {
                echo "Pulling latest code from GitHub..."
                checkout scm
            }
        }

        stage('Syntax Check') {
            steps {
                echo "Validating Python syntax on ${NODE_NAME}..."
                sh 'python3 -m py_compile app.py'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo "Building Docker image ${IMAGE_NAME}:${IMAGE_TAG}..."
                sh 'docker build -t ${IMAGE_NAME}:${IMAGE_TAG} .'
                sh 'docker images | grep ${IMAGE_NAME}'
            }
        }
    }

    post {
        always {
            echo "Cleaning workspace and dangling images..."
            sh 'docker image prune -f'
            cleanWs()
        }
    }
}
