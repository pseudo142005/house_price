pipeline {
    agent any
    stages {
        stage('fetch data from github') {
            steps {
                 git branch: 'main', url: 'https://github.com/pseudo142005/house_price.git'
            }
        }
        stage('Build Image') {
            steps {
                sh 'docker build -t pseudo14/house_price:${BUILD_NUMBER} .'
            }
        }
	stage('Login to Docker Hub') {
            steps {
                script {
                    withCredentials([usernamePassword(credentialsId: '68e32c43-38c4-4d21-9fcd-233424458a58', passwordVariable: 'DOCKER_PASSWORD', usernameVariable: 'DOCKER_USERNAME')]) {
                        sh "echo ${DOCKER_PASSWORD} | docker login -u ${DOCKER_USERNAME} --password-stdin"
                    }
                } 
            }   
        }  
	stage("Push image to docker hub"){
                steps{
                    sh "docker push pseudo14/house_price:${BUILD_NUMBER}"
                }
            }
	
        stage('Run Model Container') {
            steps {
                sh 'docker run --rm pseudo14/house_price:${BUILD_NUMBER}'
            }
        }
    }
}
	stage("Update deployment"){
                steps{
                    sh "kubectl set image deployment house_price1 house_price=pseudo14/house_price:${BUILD_NUMBER}"
                }
            }
        }
    }
