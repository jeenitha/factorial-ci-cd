pipeline {
    agent any

    stages {
        stage('Clone Repository') {
            steps {
                // This step is actually not needed when using "Pipeline script from SCM"
                // But it's harmless to keep for explicitness
                echo "Repository is already cloned by Jenkins"
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t factorial-app:${BUILD_NUMBER} .'
                // Using ${BUILD_NUMBER} is better — creates unique tags
            }
        }

        stage('Run & Test Docker Container') {
            steps {
                sh 'docker run --rm factorial-app:${BUILD_NUMBER} 5'
                sh 'docker run --rm factorial-app:${BUILD_NUMBER} 6'
                sh 'docker run --rm factorial-app:${BUILD_NUMBER} -1'   // should show error message
            }
        }

        // Optional future stage
        // stage('Push to Registry') {
        //     steps {
        //         withCredentials([usernamePassword(credentialsId: 'dockerhub', usernameVariable: 'USER', passwordVariable: 'PASS')]) {
        //             sh "docker login -u $USER -p $PASS"
        //             sh "docker tag factorial-app:${BUILD_NUMBER} $USER/factorial-app:${BUILD_NUMBER}"
        //             sh "docker push $USER/factorial-app:${BUILD_NUMBER}"
        //         }
        //     }
        // }
    }

    post {
        always {
            sh 'docker image prune -f'   // cleanup old images (optional)
        }
    }
}