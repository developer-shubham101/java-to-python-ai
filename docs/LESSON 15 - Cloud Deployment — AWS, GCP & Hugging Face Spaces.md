# Lesson 15: Cloud Deployment — AWS, GCP & Hugging Face Spaces

You've made it to the final stage of your AI learning journey! This is where you take your trained, containerized ML model and make it accessible to the world - hosted in the cloud, available through an API or web interface.

## Goal

By the end of this lesson, you’ll know how to:

* Deploy your Dockerized ML app to the cloud (AWS EC2, GCP, or Hugging Face Spaces)
* Configure networking, ports, and environment variables
* Use cloud-based GPUs or serverless APIs
* Secure and scale your model API
* Compare different cloud deployment options for AI

---

## 🧱 1. Recap: Your Deployable Model

At this point, you already have:

* ✅ A trained model (`cifar10_cnn_model.h5`)
* ✅ A REST API built with **FastAPI** (`app.py`)
* ✅ A **Dockerfile** that packages it

We’ll now deploy this setup to different platforms.

---

## ⚙️ 2. Option 1 — Deploy on **AWS EC2**

### 🧩 Step 1: Launch an EC2 Instance

* Go to AWS Console → EC2 → *Launch Instance*
* Choose Ubuntu 22.04 (or Amazon Linux 2)
* Select instance type (t2.medium for basic CPU, g4dn for GPU)
* Configure security group → open port **8000**
* SSH into instance:

  ```bash
  ssh -i your-key.pem ubuntu@ec2-your-ip.amazonaws.com
  ```

---

### 🧩 Step 2: Install Docker

```bash
sudo apt update
sudo apt install docker.io -y
sudo systemctl start docker
sudo systemctl enable docker
```

---

### 🧩 Step 3: Pull and Run Your Model Container

If your image is on Docker Hub:

```bash
docker pull your-docker-username/image-classifier:latest
docker run -d -p 8000:8000 your-docker-username/image-classifier
```

✅ Visit
`http://<your-ec2-public-ip>:8000/docs`
You’ll see your FastAPI interface live! 🎉

---

### 🧠 Optional: Use Nginx Reverse Proxy

To make it more production-ready:

* Use **Nginx** as a reverse proxy on port 80
* Configure HTTPS via **Let’s Encrypt**
  This ensures your model is served securely.

---

## ⚙️ 3. Option 2 — Deploy on **Google Cloud Run (Serverless)**

Google Cloud Run automatically hosts your Docker container **without managing servers**.

### 🧩 Step 1: Install SDK & Authenticate

```bash
gcloud auth login
gcloud config set project <your-project-id>
```

### 🧩 Step 2: Build Container with Cloud Build

```bash
gcloud builds submit --tag gcr.io/<your-project-id>/image-classifier
```

### 🧩 Step 3: Deploy on Cloud Run

```bash
gcloud run deploy image-classifier \
  --image gcr.io/<your-project-id>/image-classifier \
  --platform managed \
  --allow-unauthenticated \
  --port 8000
```

✅ Output will include a public URL:

```
https://image-classifier-xxxx.a.run.app
```

You can now send predictions using:

```bash
curl -X POST -F "file=@cat.jpg" https://image-classifier-xxxx.a.run.app/predict
```

---

## ⚙️ 4. Option 3 — Hugging Face Spaces (Easiest Free Hosting) 💡

If you don’t want to manage infrastructure, **Hugging Face Spaces** is a free way to host ML models with UI using **Gradio** or **Streamlit**.

---

### 🧩 Step 1: Create a New Space

* Go to [huggingface.co/spaces](https://huggingface.co/spaces)
* Click **New Space**
* Choose:

  * SDK: **Gradio**
  * Visibility: **Public or Private**
  * Hardware: CPU (or GPU if available)

---

### 🧩 Step 2: Add Files

Upload:

* `app.py` (your FastAPI/Gradio code)
* `requirements.txt`
* `cifar10_cnn_model.h5`

---

### 🧩 Step 3: Use Gradio UI

Example `app.py` using **Gradio**:

```python
import gradio as gr
from tensorflow.keras.models import load_model
import numpy as np
from PIL import Image

model = load_model("cifar10_cnn_model.h5")
class_names = ['airplane', 'automobile', 'bird', 'cat', 'deer',
               'dog', 'frog', 'horse', 'ship', 'truck']

def predict(img):
    img = img.resize((32, 32))
    img_array = np.expand_dims(np.array(img) / 255.0, 0)
    preds = model.predict(img_array)[0]
    return {class_names[i]: float(preds[i]) for i in range(10)}

gr.Interface(
    fn=predict,
    inputs=gr.Image(type="pil"),
    outputs=gr.Label(num_top_classes=3),
    title="CIFAR-10 Image Classifier"
).launch()
```

✅ The space automatically builds and hosts your model at:

```
https://huggingface.co/spaces/your-username/image-classifier
```

And provides a beautiful, interactive **web UI**! 🌟

---

## 🧱 5. Comparing Cloud Options

| Platform                | Type       | Cost            | Best For                 | Deployment Time |
| ----------------------- | ---------- | --------------- | ------------------------ | --------------- |
| **AWS EC2**             | VM         | Pay per hour    | Full control, production | ~10 min         |
| **GCP Cloud Run**       | Serverless | Pay per request | Scalable APIs            | ~5 min          |
| **Hugging Face Spaces** | Free       | Free (limited)  | Demos, prototypes        | ~2 min          |

---

## 🧠 6. Bonus: Scaling & Monitoring in Cloud

### Scaling

* AWS: Use **Load Balancers + Auto Scaling Groups**
* GCP: Cloud Run scales automatically
* Hugging Face: Manual scaling (Pro plan only)

### Monitoring

* **Prometheus + Grafana** for API metrics
* **CloudWatch** (AWS) or **Stackdriver** (GCP) for logs
* Log prediction data for performance tracking

---

## ⚙️ 7. Security Best Practices

| Concern                    | Solution                            |
| -------------------------- | ----------------------------------- |
| Unauthorized access        | Add API key or token authentication |
| Model theft                | Obfuscate code or host privately    |
| Sensitive data             | Use HTTPS and encrypted storage     |
| Dependency vulnerabilities | Scan images with `docker scan`      |

---

## 🧠 Mini Quiz

1. What’s the key benefit of containerizing before deploying to cloud?
2. Which deployment option is serverless?
3. Why is model versioning important for retraining?
4. What’s the main difference between Hugging Face Spaces and EC2?
5. How can you secure your model API in production?

---

## 💻 Challenge Exercise

Try deploying your image classifier on **one platform of your choice**:

1. Deploy to AWS EC2 or GCP Cloud Run
2. Make sure the `/predict` endpoint is accessible
3. Send an image from your local machine and verify prediction
4. (Bonus) Add a simple HTML frontend to upload images via the API

---

## 🧩 Summary

| Stage           | Tool                   | Purpose                        |
| --------------- | ---------------------- | ------------------------------ |
| Model           | TensorFlow/Keras       | Build and train neural network |
| API             | FastAPI / Gradio       | Serve predictions              |
| Container       | Docker                 | Package model environment      |
| Deploy          | AWS, GCP, Hugging Face | Host your model in the cloud   |
| Automate        | GitHub Actions         | CI/CD pipeline                 |
| Scale & Monitor | Cloud Run, Prometheus  | Production readiness           |

---

🎓 **You’ve completed the full AI/ML Learning Journey!** 🎓

From Python → NumPy → Pandas → ML → Deep Learning → Deployment → MLOps → Cloud Hosting
you now have the full skillset to **build, train, and deploy AI systems end-to-end.**

---

### 🏁 What You Can Do Next

1. **Start a Portfolio Project**

   * Build and deploy your own model (image, NLP, or recommendation)
   * Share it on GitHub + Hugging Face Spaces

2. **Learn Specialized Tracks**

   * 📷 Computer Vision (OpenCV, CNNs, YOLO)
   * 🧠 NLP (Transformers, BERT, GPT, LangChain)
   * 📊 MLOps Engineering (MLflow, Airflow, Kubeflow)

3. **Deploy a Real App**

   * Combine FastAPI + React frontend
   * Serve from AWS/GCP + Docker
   * Use your own dataset
 