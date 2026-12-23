---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-autoTraverseOffMeshLink.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-autoTraverseOffMeshLink.html"
source_sha256: fad909f1693acf94cc05d7339b66742046c882cdf699471a150ab4c4380d7f7b
---

# [NavMeshAgent](AI.NavMeshAgent.md).autoTraverseOffMeshLink

## Declaration

```csharp
public bool autoTraverseOffMeshLink;
```

### Description

Should the agent move across OffMeshLinks automatically?

Off-mesh links are used to connect disjoint regions of the NavMesh. Usually, a character should be able to pass through or *traverse* a link automatically, which will happen if this property is set to true. However, it can also be set to false in cases where special control over movement is needed.  
  
Additional resources: [isOnOffMeshLink](AI.NavMeshAgent-isOnOffMeshLink.md), [CompleteOffMeshLink](AI.NavMeshAgent.CompleteOffMeshLink.md).
