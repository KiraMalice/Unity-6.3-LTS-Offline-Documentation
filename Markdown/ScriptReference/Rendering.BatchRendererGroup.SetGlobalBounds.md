---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.SetGlobalBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.SetGlobalBounds.html"
source_sha256: c56234289f23e9dee1afee427bb0f1adc8b6b7a65d59c14010991a623d34375a
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).SetGlobalBounds

## Declaration

```csharp
public void SetGlobalBounds(Bounds bounds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bounds | The center and the size of the global batch bounding box. |

### Description

Set the bounds of the `BatchRendererGroup`. The bounds should encapsulate the render bounds of every object rendered with this `BatchRendererGroup`. Unity uses these bounds internally for culling.
