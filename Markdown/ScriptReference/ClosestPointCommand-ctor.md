---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClosestPointCommand-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClosestPointCommand-ctor.html"
source_sha256: ecb319fb6d7240be283e12c90942d292bef7aef05ed019e9dc76d1585bd1ca2a
---

# ClosestPointCommand Constructor

## Declaration

```csharp
public ClosestPointCommand(Vector3 point,
int colliderInstanceID,
Vector3 position,
Quaternion rotation,
Vector3 scale);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | Location you want to find the closest point to. |
| colliderInstanceID | The ID of the Collider that you find the closest point on. |
| position | The position of the Collider. |
| rotation | The rotation of the Collider. |
| scale | The global scale of the Collider. |

### Description

Create a ClosestPointCommand using Instance ID of the Collider.

---

## Declaration

```csharp
public ClosestPointCommand(Vector3 point,
Collider collider,
Vector3 position,
Quaternion rotation,
Vector3 scale);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | Location you want to find the closest point to. |
| collider | The Collider that you find the closest point on. |
| position | The position of the Collider. |
| rotation | The rotation of the Collider. |
| scale | The global scale of the Collider. |

### Description

Schedule a batch of closest points which are performed in a job.

Can only be invoked from the main thread, since Unity Components are unavailable off the main thread. In the threaded context, use the other constructor that accepts Instance ID instead.
