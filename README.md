# CI Pipeline and Kubernetes Deployment for a FastAPI App

Done: FastAPI, Docker, GitHub Actions, local Kubernetes. Planned: AWS, Terraform, Argo CD, monitoring.

Do one step at a time. Steps 1-5 need no AWS account.

## 1. Run the app (needs Python)
    cd app
    python -m pip install -r requirements.txt
    python -m uvicorn main:app --reload
Open http://localhost:8000. Stop with Ctrl+C.

## 2. Test it (inside app/)
    python -m pytest

## 3. Docker (from the main folder)
    docker build -t devops-app:local app
    docker run --rm -p 8000:8000 devops-app:local

## 4. GitHub
Create an empty repository named devops-project, then:

    git init
    git add .
    git commit -m "Add DevOps project"
    git branch -M main
    git remote add origin https://github.com/YOUR_USER/devops-project.git
    git push -u origin main
Check the Actions tab. "test" should run; "deploy" is skipped until AWS is set up.
If you already pushed an earlier main.py to this repository, ask for help before pushing.

## 5. Kubernetes on your laptop (needs Minikube and kubectl)
    minikube start
    minikube image load devops-app:local
    kubectl apply -f k8s/
    kubectl port-forward svc/devops-app 8080:80
Open http://localhost:8080.

## 6. AWS (COSTS MONEY while running)
1. Set a budget alert. Install AWS CLI, Terraform 1.10+ and Helm; run `aws configure`.
2. Create a private, versioned S3 bucket in ap-south-1.
3. Replace YOUR_BUCKET and YOUR_USER in terraform/main.tf, and YOUR_USER in argocd/application.yaml.
4. Build the servers:

       cd terraform
       terraform init
       terraform apply
       cd ..
       aws eks update-kubeconfig --region ap-south-1 --name devops-eks
5. In GitHub: Settings > Secrets and variables > Actions > Variables. Add AWS_ROLE_ARN (the ci_role_arn output).
6. Commit and push your changes. Make a small edit in app/ so the pipeline runs, wait for it to pass, then `git pull`.
7. Install the tools:

       helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
       helm repo add argo https://argoproj.github.io/argo-helm
       helm repo update
       helm install monitoring prometheus-community/kube-prometheus-stack -n monitoring --create-namespace
       helm install argocd argo/argo-cd -n argocd --create-namespace
       kubectl apply -f argocd/application.yaml
       kubectl apply -f monitoring/servicemonitor.yaml
   A public GitHub repository is assumed.

## 7. Clean up
    cd terraform
    terraform destroy
Delete the S3 bucket separately, and check the AWS console for leftovers.
