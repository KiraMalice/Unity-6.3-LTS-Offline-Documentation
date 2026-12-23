---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.ClosestPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.ClosestPoint.html"
source_sha256: 9265eb817c62e93adac867d9f3b16ef0f40b4821c5a79840e9d98d6906be9a81
---

# [Physics](Physics.md).ClosestPoint

## Declaration

```csharp
public static Vector3 ClosestPoint(Vector3 point,
Collider collider,
Vector3 position,
Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | Location you want to find the closest point to. |
| collider | The collider that you find the closest point on. |
| position | The position of the collider. |
| rotation | The rotation of the collider. |

### Returns

**Vector3**
The point on the collider that is closest to the specified location.

### Description

Returns a point on the given collider that is closest to the specified location.

Note that in case the specified location is inside the collider, or exactly on the boundary of it, the input location is returned instead.  
  
The collider can only be BoxCollider, SphereCollider, CapsuleCollider or a convex MeshCollider.  
  
Additional resources: [Collider.ClosestPoint](Collider.ClosestPoint.md).
