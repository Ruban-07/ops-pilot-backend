from app.database import SessionLocal, engine
from app import models
from app.services.rag_service import rag_service

def seed():
    # Create tables if they don't exist
    models.Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    # Check if we already have runbooks
    if db.query(models.Runbook).count() > 0:
        print("Runbooks already existence in DB. Cleaning up for fresh seed...")
        db.query(models.Runbook).delete()
        db.commit()

    sample_runbooks = [
    {
      "title": "Database Connection Timeout",
      "description": "Application services cannot establish a connection to the database and requests are timing out.",
      "cause": "High database load, connection pool exhaustion, network latency, or database service downtime.",
      "steps": [
        "Check database CPU and memory usage from monitoring dashboard",
        "Verify the number of active connections in the database",
        "Inspect application connection pool configuration",
        "Restart application instances if connections are stuck",
        "Scale database resources if load is too high",
        "Confirm application requests succeed after mitigation"
      ]
    },
    {
      "title": "Database Slow Queries",
      "description": "API requests are slow because database queries are taking excessive time to execute.",
      "cause": "Missing indexes, inefficient queries, large dataset scans, or resource contention.",
      "steps": [
        "Identify slow queries using database slow query logs",
        "Check if indexes exist for frequently queried columns",
        "Analyze query execution plans",
        "Optimize queries or add indexes",
        "Monitor query performance after deployment"
      ]
    },
    {
      "title": "Redis Cache Miss Storm",
      "description": "A sudden spike in database load caused by many cache misses from Redis.",
      "cause": "Cache expiration, Redis restart, or improper TTL configuration.",
      "steps": [
        "Check Redis server health and memory usage",
        "Verify cache TTL settings",
        "Check if Redis recently restarted",
        "Gradually warm up cache using background jobs",
        "Monitor database load to confirm stabilization"
      ]
    },
    {
      "title": "Redis Memory Eviction",
      "description": "Redis is evicting keys due to memory pressure, causing frequent cache misses.",
      "cause": "Memory limit reached or improper eviction policy configuration.",
      "steps": [
        "Check Redis memory usage using INFO command",
        "Verify configured maxmemory value",
        "Inspect eviction policy configuration",
        "Increase Redis memory if required",
        "Monitor eviction metrics to ensure stability"
      ]
    },
    {
      "title": "API Returning 500 Errors",
      "description": "Users experience internal server errors when calling the API.",
      "cause": "Unhandled exceptions, dependency failures, or misconfigured environment variables.",
      "steps": [
        "Check application logs for stack traces",
        "Identify failing endpoint",
        "Verify connectivity to dependent services",
        "Check environment variables and configuration",
        "Rollback recent deployment if necessary",
        "Confirm API responses return successfully"
      ]
    },
    {
      "title": "Authentication Service Failure",
      "description": "Users cannot log in and authentication requests fail.",
      "cause": "JWT validation errors, OAuth provider outage, or misconfigured authentication service.",
      "steps": [
        "Check authentication service logs",
        "Verify OAuth or identity provider availability",
        "Inspect token validation configuration",
        "Restart authentication service if needed",
        "Validate login flow after recovery"
      ]
    },
    {
      "title": "Service Crash Loop",
      "description": "Application container repeatedly crashes and restarts.",
      "cause": "Configuration errors, memory leaks, or missing dependencies.",
      "steps": [
        "Check container logs for crash reason",
        "Inspect recent deployment changes",
        "Verify environment variables and configuration",
        "Roll back deployment if required",
        "Restart service and monitor stability"
      ]
    },
    {
      "title": "High CPU Usage on Application Server",
      "description": "Application servers show unusually high CPU utilization.",
      "cause": "Traffic spike, inefficient code, infinite loops, or heavy background jobs.",
      "steps": [
        "Identify processes consuming CPU",
        "Check request traffic patterns",
        "Inspect recent code changes",
        "Scale application instances if needed",
        "Optimize problematic code or queries"
      ]
    },
    {
      "title": "Memory Leak in Application",
      "description": "Application memory usage continuously increases leading to crashes.",
      "cause": "Improper object cleanup, memory leaks in code, or long-running processes.",
      "steps": [
        "Monitor memory usage metrics",
        "Identify services consuming excessive memory",
        "Restart affected service as temporary mitigation",
        "Investigate memory usage in application profiling tools",
        "Deploy fix and monitor memory stability"
      ]
    },
    {
      "title": "Disk Space Full",
      "description": "Server disk space is exhausted causing application failures.",
      "cause": "Large log files, uncleaned temporary files, or unexpected data growth.",
      "steps": [
        "Check disk usage using system monitoring tools",
        "Identify large directories or files",
        "Clean old logs and temporary files",
        "Increase disk capacity if required",
        "Implement log rotation policy"
      ]
    },
    {
      "title": "Kubernetes Pod CrashLoopBackOff",
      "description": "Kubernetes pod repeatedly fails and enters CrashLoopBackOff state.",
      "cause": "Application crash, invalid configuration, or missing dependencies.",
      "steps": [
        "Inspect pod logs using kubectl logs",
        "Describe pod to view events",
        "Verify container environment variables",
        "Check resource limits configuration",
        "Redeploy or roll back deployment"
      ]
    },
    {
      "title": "Kubernetes Image Pull Error",
      "description": "Pods fail to start because container images cannot be pulled.",
      "cause": "Invalid image tag, registry authentication failure, or network issues.",
      "steps": [
        "Verify container image tag",
        "Check container registry availability",
        "Validate image pull secrets",
        "Update deployment configuration",
        "Redeploy application"
      ]
    },
    {
      "title": "High API Latency",
      "description": "API responses are significantly slower than normal.",
      "cause": "Database slowness, increased traffic, or inefficient code execution.",
      "steps": [
        "Check application latency metrics",
        "Identify slow endpoints",
        "Inspect database query performance",
        "Scale application instances if needed",
        "Deploy optimizations and verify latency reduction"
      ]
    },
    {
      "title": "Kafka Consumer Lag",
      "description": "Kafka consumers fall behind and message processing delays increase.",
      "cause": "Consumer processing slowdown, increased message production, or consumer crash.",
      "steps": [
        "Check consumer lag metrics",
        "Verify consumer service health",
        "Scale consumer instances",
        "Inspect message processing errors",
        "Confirm lag decreases after scaling"
      ]
    },
    {
      "title": "Message Queue Backlog",
      "description": "Message queue size increases rapidly indicating processing delays.",
      "cause": "Worker failures, high traffic, or slow message processing.",
      "steps": [
        "Check queue depth metrics",
        "Verify worker service status",
        "Scale worker instances",
        "Investigate failed message processing",
        "Confirm queue backlog reduction"
      ]
    },
    {
      "title": "External API Dependency Failure",
      "description": "Application functionality fails due to external API outage.",
      "cause": "Third-party service downtime or network issues.",
      "steps": [
        "Check status page of external provider",
        "Inspect application logs for API errors",
        "Enable fallback or retry mechanism",
        "Temporarily disable dependent features if necessary",
        "Monitor provider recovery"
      ]
    },
    {
      "title": "DNS Resolution Failure",
      "description": "Services cannot resolve hostnames leading to connection errors.",
      "cause": "DNS server outage or incorrect DNS configuration.",
      "steps": [
        "Check DNS resolution using nslookup or dig",
        "Verify DNS server configuration",
        "Restart DNS service if necessary",
        "Use alternate DNS server temporarily",
        "Confirm hostname resolution works"
      ]
    },
    {
      "title": "Load Balancer Unhealthy Targets",
      "description": "Load balancer marks backend services as unhealthy.",
      "cause": "Service crash, health check failure, or network issue.",
      "steps": [
        "Check backend service health",
        "Inspect health check configuration",
        "Verify network connectivity",
        "Restart unhealthy instances",
        "Confirm load balancer health status"
      ]
    },
    {
      "title": "Rate Limit Triggered",
      "description": "Clients receive rate limit errors when calling APIs.",
      "cause": "Traffic spike or incorrect rate limit configuration.",
      "steps": [
        "Check API gateway rate limit configuration",
        "Inspect request traffic patterns",
        "Increase rate limits temporarily if needed",
        "Implement request throttling",
        "Monitor request success rate"
      ]
    },
    {
      "title": "SSL Certificate Expired",
      "description": "Users cannot access services due to expired SSL certificate.",
      "cause": "Certificate renewal failure or misconfiguration.",
      "steps": [
        "Verify certificate expiration date",
        "Renew SSL certificate",
        "Update certificate in load balancer or server",
        "Restart services if required",
        "Confirm HTTPS connection works"
      ]
    },
    {
      "title": "Network Latency Spike",
      "description": "Sudden increase in network latency affecting application performance.",
      "cause": "Network congestion, infrastructure issues, or cloud provider problems.",
      "steps": [
        "Check network monitoring metrics",
        "Identify affected services",
        "Inspect cloud provider status",
        "Reroute traffic if necessary",
        "Monitor latency improvement"
      ]
    },
    {
      "title": "Service Deployment Failure",
      "description": "New deployment fails and services do not start correctly.",
      "cause": "Invalid configuration, missing environment variables, or dependency errors.",
      "steps": [
        "Check deployment logs",
        "Verify configuration settings",
        "Inspect environment variables",
        "Roll back to previous stable version",
        "Redeploy after fixing issues"
      ]
    },
    {
      "title": "Background Worker Not Processing Jobs",
      "description": "Background jobs remain pending and are not processed.",
      "cause": "Worker service failure or queue misconfiguration.",
      "steps": [
        "Check worker service health",
        "Inspect job queue status",
        "Restart worker processes",
        "Verify job processing logs",
        "Confirm jobs are processed successfully"
      ]
    },
    {
      "title": "Sudden Traffic Spike",
      "description": "Unexpected increase in incoming requests impacting system performance.",
      "cause": "Marketing campaign, bot traffic, or DDoS attack.",
      "steps": [
        "Analyze traffic patterns",
        "Enable rate limiting if necessary",
        "Scale application instances",
        "Block malicious IP addresses",
        "Monitor system performance"
      ]
    },
    {
      "title": "Configuration Drift Detected",
      "description": "Production configuration differs from expected configuration.",
      "cause": "Manual changes or incorrect deployment scripts.",
      "steps": [
        "Compare current configuration with version control",
        "Identify unexpected changes",
        "Restore correct configuration",
        "Redeploy services if necessary",
        "Implement configuration management controls"
      ]
    },
    {
      "title": "Database Replication Lag",
      "description": "Replica database is significantly behind the primary database.",
      "cause": "High write load or network latency between replicas.",
      "steps": [
        "Check replication lag metrics",
        "Inspect replication process logs",
        "Reduce heavy write operations temporarily",
        "Restart replication service if required",
        "Confirm replication catches up"
      ]
    },
    {
      "title": "Object Storage Access Failure",
      "description": "Application cannot access files from object storage.",
      "cause": "Credential issues, permission errors, or service outage.",
      "steps": [
        "Verify storage service availability",
        "Check access credentials",
        "Inspect permission configuration",
        "Retry file access operations",
        "Confirm storage access works"
      ]
    },
    {
      "title": "Container Resource Limit Reached",
      "description": "Containers are throttled or killed due to resource limits.",
      "cause": "CPU or memory limits set too low.",
      "steps": [
        "Inspect container resource metrics",
        "Check Kubernetes resource limits",
        "Increase limits if necessary",
        "Scale pods horizontally",
        "Monitor resource utilization"
      ]
    },
    {
      "title": "Logging Pipeline Failure",
      "description": "Logs are not being collected or visible in monitoring systems.",
      "cause": "Logging agent crash or pipeline configuration error.",
      "steps": [
        "Check logging agent status",
        "Inspect log collector configuration",
        "Restart logging service",
        "Verify logs are being forwarded",
        "Confirm logs appear in monitoring system"
      ]
    },
    {
      "title": "Monitoring Alerts Not Triggering",
      "description": "Monitoring system fails to send alerts during incidents.",
      "cause": "Misconfigured alert rules or monitoring service outage.",
      "steps": [
        "Verify monitoring service health",
        "Check alert rule configuration",
        "Trigger test alert",
        "Fix misconfigured alert thresholds",
        "Confirm alerts are delivered"
      ]
    }
  ]

    for rb_data in sample_runbooks:
        # We include cause in the description for indexing/storage if model doesn't have a 'cause' field
        description_with_cause = f"{rb_data['description']}\nPotential Causes: {rb_data['cause']}"
        
        # Save to Postgres
        db_runbook = models.Runbook(
            title=rb_data['title'],
            description=description_with_cause,
            steps=rb_data['steps']
        )
        db.add(db_runbook)
        db.commit()
        db.refresh(db_runbook)
        
        # Save to ChromaDB
        rag_service.add_runbook(
            runbook_id=db_runbook.id,
            title=db_runbook.title,
            description=db_runbook.description,
            steps=db_runbook.steps
        )
        print(f"Seeded runbook: {db_runbook.title}")

    db.close()

if __name__ == "__main__":
    seed()
