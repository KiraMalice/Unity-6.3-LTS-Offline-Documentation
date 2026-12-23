---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.DrawingSettings-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.DrawingSettings-ctor.html"
source_sha256: 74c2f86fcbf631d5c9b3754e18d0103c2768d14557e50ae4e6ad4d0ea4dead7e
---

# DrawingSettings Constructor

## Declaration

```csharp
public DrawingSettings(Rendering.ShaderTagId shaderPassName,
Rendering.SortingSettings sortingSettings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shaderPassName | Shader pass to use. |
| sortingSettings | Describes the methods to sort objects during rendering. |

### Description

Create a draw settings struct.

Additional resources: ScriptableRenderContext.DrawRenderers.
