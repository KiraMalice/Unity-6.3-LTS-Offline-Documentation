---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-path.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-path.html"
source_sha256: 95211195f8bc1f8d7288c48222327069859535ae408ef7ae65929da0d350ad7f
---

# [NavMeshAgent](AI.NavMeshAgent.md).path

## Declaration

```csharp
public AI.NavMeshPath path;
```

### Description

Property to get and set the current path.

This property can be useful for GUI, debugging and other purposes to get the points of the path calculated by the navigation system. Additionally, a path created from user code can be set for the agent to follow in the usual way. An example of this might be a patrol route designed for coverage rather than optimal distance between two points.
