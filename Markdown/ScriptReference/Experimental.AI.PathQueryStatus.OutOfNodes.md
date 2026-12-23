---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.PathQueryStatus.OutOfNodes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.PathQueryStatus.OutOfNodes.html"
source_sha256: 7167c84f858de74b72e88640f0b5e2c343d7ef7574402d43a9628aa5cfad5916
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [PathQueryStatus](Experimental.AI.PathQueryStatus.md).OutOfNodes

## Declaration

```csharp
Obsolete
```

### Description

Query ran out of node stack space during a search.

This happens when the query has visited more nodes than there is room in the Experimental.AI.NavMeshQuery. To fix this issue try a larger value for the `pathNodePoolSize` parameter when creating the Experimental.AI.NavMeshQuery.
