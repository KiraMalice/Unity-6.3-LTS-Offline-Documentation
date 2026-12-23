---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-autoRepath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-autoRepath.html"
source_sha256: 767af7db1a021fd54e52fc6156628b05fb3cdcbabb72af07b8eb75790d55657e
---

# [NavMeshAgent](AI.NavMeshAgent.md).autoRepath

## Declaration

```csharp
public bool autoRepath;
```

### Description

Should the agent attempt to acquire a new path if the existing path becomes invalid?

A new path calculation is also attempted aquired if the agent reaches the end of a partial and stale path.
