---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshHit-mask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshHit-mask.html"
source_sha256: 3497b8269af4c168fb49e3355de3ed1baef9a94dacc6d6f28a6f680ff78a190f
---

# [NavMeshHit](AI.NavMeshHit.md).mask

## Declaration

```csharp
public int mask;
```

### Description

Bitmask that specifies the NavMesh area type at the point of hit.

The index at which the binary representation of the integer contains a bit turned on is the number of the area type.  
If the query proceeds uninterrupted to the target position, the `mask` represents the area type of the NavMesh polygon where the resulting position lies.  
When the query terminates at the edge of a NavMesh polygon that is of a different type than the ones allowed by the input parameters, the `mask` represents the area type of the polygon that blocks the query.  
When the query terminates at an edge of the NavMesh the `mask` is 0, to signify that there is no polygon beyond that position.
