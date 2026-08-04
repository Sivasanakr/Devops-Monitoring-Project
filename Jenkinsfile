pipeline {
    agent any

    environment {
        IMAGE_NAME = "sivasankarkasula/monitoring-app"
    }

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                    credentialsId: 'github',
                    url: 'https://github.com/Sivasanakr/DevOps-Monitoring-Project.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                    sh '''
                    docker build \
                    --no-cache \
                    --progress=plain \
                    -t $IMAGE_NAME:latest \
                    ./app
                     '''            }
        }

        stage('Docker Login') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-cred',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {

                    sh '''
                    echo $DOCKER_PASS | docker login \
                    -u $DOCKER_USER \
                    --password-stdin
                    '''
                }
            }
        }

        stage('Push Image') {
            steps {
                sh 'docker push $IMAGE_NAME:latest'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                docker stop monitoring-app || true
                docker rm monitoring-app || true

                docker run -d \
                --name monitoring-app \
                -p 5000:5000 \
                $IMAGE_NAME:latest
                '''
            }
        }

    }

    post {
        success {
            echo 'Deployment Successful'
        }

        failure {
            echo 'Deployment Failed'
        }
    }
}
