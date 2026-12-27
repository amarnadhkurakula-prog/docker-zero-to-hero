# Apache practice source

This is a small new sample rather than the exact ShopNest code shown in Amar's original screenshot. From this directory:

```powershell
docker build -t myapp .
docker run -d --name e-com -p 127.0.0.1:1234:80 myapp
```

Open http://localhost:1234. This demonstrates HTML, CSS and a client-side cart counter, not an operational store.
