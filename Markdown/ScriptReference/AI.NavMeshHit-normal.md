---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshHit-normal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshHit-normal.html"
source_sha256: c580342fb6995c888cc5706d723f3bd8e6c7fcb0e5e42db86f8d08cada97c9b3
---

# [NavMeshHit](AI.NavMeshHit.md).normal

## Declaration

```csharp
public Vector3 normal;
```

### Description

Normal of the polygon edge where the query terminates.

The vector points towards the inner side of the last NavMesh polygon that the query traverses.   
  
If the query terminates inside a polygon, and is therefore not blocked by an edge, the normal is [Vector3.zero](Vector3-zero.md).  
  
**Note:** None of the query methods returns the normal of the polygon itself.
