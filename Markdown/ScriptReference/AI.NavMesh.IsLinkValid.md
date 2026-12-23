---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.IsLinkValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.IsLinkValid.html"
source_sha256: f26766e89a93fcab720d0f36a5ce27d0e85186a40063e197c474cf7fd32019ad
---

# [NavMesh](AI.NavMesh.md).IsLinkValid

## Declaration

```csharp
public static bool IsLinkValid(AI.NavMeshLinkInstance handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The identifier of the link instance to check. |

### Returns

**bool**
True if the NavMesh link is added to the navigation system - otherwise false.

### Description

Determines whether the link instance is part of the current data used for navigation.
