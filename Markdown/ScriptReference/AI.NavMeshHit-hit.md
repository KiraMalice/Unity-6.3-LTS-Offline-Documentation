---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshHit-hit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshHit-hit.html"
source_sha256: 2ffe3383104ab4fb41281feca7adab8fb7a75fc688775e03325ac1f751c04224
---

# [NavMeshHit](AI.NavMeshHit.md).hit

## Declaration

```csharp
public bool hit;
```

### Description

Flag set when the query encounters a particular valid situation.

The queries set this flag differently. [NavMesh.SamplePosition](AI.NavMesh.SamplePosition.md) reports `hit` as true every time it returns a valid position on the NavMesh. The rest of the methods report `hit` as true when the edge of a NavMesh polygon blocks the query before it can reach the target position. In all other cases `hit` is false.
