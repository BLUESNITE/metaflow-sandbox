# Metaflow on Kubernetes via Argo CD – Starter Kit

## 구조
```
metaflow-hello/
├─ flow.py
├─ requirements.txt
├─ Dockerfile
└─ k8s/
   ├─ 00-namespace.yaml
   ├─ 10-job-metaflow-hello.yaml
   └─ 90-argocd-application.yaml
```

## 빌드 & 푸시
```bash
REGISTRY_IMAGE="ghcr.io/your-id/metaflow-hello:0.1.0"   # 실제로 변경
docker build -t ${REGISTRY_IMAGE} .
docker push ${REGISTRY_IMAGE}
# k8s/10-job-metaflow-hello.yaml 의 image 필드도 같은 값으로 변경
```

## Argo CD 배포
```bash
# 네임스페이스 적용
kubectl apply -f k8s/00-namespace.yaml

# (이미 설치되어 있다면 생략) Argo CD 설치
# kubectl create namespace argocd
# kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml

# Application 적용
kubectl apply -f k8s/90-argocd-application.yaml -n argocd
```

## 실행/로그 확인 (moon-dev 네임스페이스)
```bash
kubectl get jobs -n moon-dev
kubectl logs -l job-name=metaflow-hello -n moon-dev --tail=100
```
