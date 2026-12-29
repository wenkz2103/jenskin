pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Source code checked out by Jenkins'
            }
        }

        stage('Set up Python') {
            steps {
                bat 'py -3 -m venv .venv'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '".venv\\Scripts\\python.exe" -m pip install --upgrade pip'
                bat '".venv\\Scripts\\python.exe" -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat '".venv\\Scripts\\python.exe" -m pytest -v'
            }
        }

        stage('Build Check') {
            steps {
                bat '".venv\\Scripts\\python.exe" -m compileall -q app tests'
                echo 'Build check completed'
            }
        }
    }

    post {
        always {
            echo 'Pipeline finished. Check the stage results above.'
        }
    }
}
