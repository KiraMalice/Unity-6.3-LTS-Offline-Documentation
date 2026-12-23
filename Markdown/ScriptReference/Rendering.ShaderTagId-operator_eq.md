---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShaderTagId-operator_eq.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShaderTagId-operator_eq.html"
source_sha256: 880872ae63f2328dd173abcc8e549eae1c9dae98e01d23d3ee5b93467fc48469
---

# [ShaderTagId](Rendering.ShaderTagId.md).operator ==

## Declaration

```csharp
public static bool operator ==(Rendering.ShaderTagId tag1,
Rendering.ShaderTagId tag2);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tag1 | The first `ShaderTagId` to compare. |
| tag2 | The second `ShaderTagId` to compare. |

### Description

Checks if two `ShaderTagId`s refer to the same string.

This is equivalent to calling [Equals](Rendering.ShaderTagId.Equals.md).
