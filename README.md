# Healthcare Clinic Management Microservices Boilerplate

This boilerplate provides the foundation for a 6-microservice architecture using Python/FastAPI with an Nginx API Gateway. 

## Included Services

| Service Name | Native Port | Gateway Route (/ prefix) | Native Swagger UI | Gateway Swagger UI |
|--------------|-------------|----------------------------|-------------------|--------------------|
| Patient      | 8001        | `/patients`                | [localhost:8001/docs](http://localhost:8001/docs) | [localhost:8080/patients/docs](http://localhost:8080/patients/docs) |
| Staff        | 8002        | `/staff`                   | [localhost:8002/docs](http://localhost:8002/docs) | [localhost:8080/staff/docs](http://localhost:8080/staff/docs) |
| Appointment  | 8003        | `/appointments`            | [localhost:8003/docs](http://localhost:8003/docs) | [localhost:8080/appointments/docs](http://localhost:8080/appointments/docs) |
| Medical Recs | 8004        | `/medical-records`         | [localhost:8004/docs](http://localhost:8004/docs) | [localhost:8080/medical-records/docs](http://localhost:8080/medical-records/docs) |
| Pharmacy     | 8005        | `/pharmacy`                | [localhost:8005/docs](http://localhost:8005/docs) | [localhost:8080/pharmacy/docs](http://localhost:8080/pharmacy/docs) |
| Billing      | 8006        | `/billing`                 | [localhost:8006/docs](http://localhost:8006/docs) | [localhost:8080/billing/docs](http://localhost:8080/billing/docs) |

## Prerequisites
- Python 3.8+
- [Nginx](http://nginx.org/en/download.html) (Local Installation for Windows)

## Local Execution Instructions

### 1. Install Dependencies
Open a command prompt in this root directory and install the necessary Python packages:
```cmd
pip install -r requirements.txt
```

### 2. Start the Microservices
A batch script is provided to spin up all 6 microservices easily. By default, it opens 6 new command windows running `uvicorn` so they are isolated and can be killed individually by closing the window.
```cmd
start_all.bat
```

### 3. Setup and Start Nginx
1. Download Nginx for Windows and extract it anywhere on your machine (e.g. `C:\nginx`).
2. Notice the `gateway/nginx.conf` file provided in this boilerplate.
3. Open a command prompt and start Nginx using our specific configuration file:
```cmd
cd C:\path\to\nginx
nginx -c "C:\Users\ASUS\OneDrive\Desktop\MTIT Assignment 2\gateway\nginx.conf"
```
*(Alternatively, you can copy the contents of `gateway/nginx.conf` into your default `C:\nginx\conf\nginx.conf` and simply run `nginx.exe`)*

### Troubleshooting Nginx
- **Reloading Config:** If you make changes to `nginx.conf`, run `nginx -s reload`.
- **Stopping Nginx:** Run `nginx -s stop` or `nginx -s quit`.

## Swagger Configuration Notes
Because we proxy through Nginx locally, Swagger documentation can sometimes break because the API docs do not know they are prefixed under paths like `/patients/`. 

To solve this, each FastAPI service in this boilerplate has its `FastAPI(root_path="...")` instantiated like so:
```python
app = FastAPI(root_path="/patients") # Example for Patient Service
```
This ensures Swagger mounts itself seamlessly when loaded through the Gateway URL (`localhost:8080/patients/docs`) while continuing to function natively over the local port (`localhost:8001/docs`).
