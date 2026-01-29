# 1. Prepare project to run  
    - install Python3.14 on remote server  
        * sudo apt install software-properties-common  
        * sudo add-apt-repository ppa:deadsnakes/ppa  
        * sudo apt update  
        * sudo apt install python3.14  
    - install additional tools  
        * sudo apt install python3-pip  
        * sudo apt install git  
        * sudo apt install python3-venv  
    - prepare project folder and virtual environment  
        * mkdir site  
        * python3.14 -m venv venv  
    - add flask  
        * pip install Flask  
# 2.Copy projects files to remote server  
![rsync](rsync.png)
# 3. Configure nginx for redirection request to flask application
    - add config to /etc/nginx/sites-available/default
```bash
      server {
      listen 80;
      server_name 10.97.48.27;
    
      location / {
          proxy_pass http://127.0.0.1:5000;
          proxy_set_header Host $host;
          proxy_set_header X-Real-IP $remote_addr;
          proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
          proxy_set_header X-Forwarded-Proto $scheme;
      }
    }
```
# 4. Run copied flask  project  
![run project](run_project.png)  
# 5. Check site is up from remote host  
![open site](request_from_remote_host.png)  