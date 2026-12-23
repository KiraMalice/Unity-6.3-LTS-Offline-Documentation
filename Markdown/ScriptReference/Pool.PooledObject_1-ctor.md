---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pool.PooledObject_1-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pool.PooledObject_1-ctor.html"
source_sha256: 0f05383658fc774fca01655b55600e6c6dd134478a219caeeb27175e08514450
---

# PooledObject<T0> Constructor

## Declaration

```csharp
public PooledObject<T0>(T value,
IObjectPool<T> pool);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Object to manage |
| pool | Pool owning the object |

### Description

Initializes the pooled object with a managed object and specifies the pool to which the instance is returned.
