# Architecture

## Topology

```mermaid
graph TD
    User((User)) -->|HTTP:80| HAProxy[HAProxy LB]
    
    subgraph "Private Network"
        HAProxy -->|Round Robin| App1[App Server 1]
        HAProxy -->|Round Robin| App2[App Server 2]
        
        App1 -->|WSGI| Gunicorn1[Gunicorn]
        App2 -->|WSGI| Gunicorn2[Gunicorn]
        
        Gunicorn1 -->|SQLAlchemy| DB[(MySQL Database)]
        Gunicorn2 -->|SQLAlchemy| DB
    end
    
    App1 -->|Reverse Proxy| Nginx1[Nginx]
    App2 -->|Reverse Proxy| Nginx2[Nginx]
```

## detailed Network Flow

1.  **Ingress**: Traffic hits Public IP of HAProxy VM.
2.  **Balancing**: HAProxy forwards request to one of the App Servers (192.168.1.x).
3.  **Proxy**: Nginx on App Server receives request on port 80, forwards to Unix Socket.
4.  **Application**: Gunicorn processes request via Flask.
5.  **Persistence**: Flask connects to MySQL VM (192.168.1.100) on port 3306.
