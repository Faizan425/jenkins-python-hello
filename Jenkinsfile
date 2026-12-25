pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Checking Python application...'

                sh 'python3 --version'
                sh 'python3 -m compileall -q hello.py tests'
            }
        }

        stage('Test') {
            steps {
                echo 'Running unit tests...'

                sh 'python3 -m unittest discover -s tests -v'
            }
        }

        stage('Run') {
            steps {
                echo 'Executing application...'

                sh 'python3 hello.py'
            }
        }
    }

    post {
        success {
            echo 'All stages completed successfully!'
        }

        failure {
            echo 'Something went wrong. Check the build logs.'
        }
    }
}
