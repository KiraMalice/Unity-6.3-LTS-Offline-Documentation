---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShaderTagId-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShaderTagId-ctor.html"
source_sha256: c6a76891258c237076bbd9f8df224fd0442f928ef139b2b120dae5590b204414
---

# ShaderTagId Constructor

## Declaration

```csharp
public ShaderTagId(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The string this `ShaderTagId` should represent. |

### Description

Gets or creates a `ShaderTagId` representing the given string.

If `name` is an empty string, the resultant `ShaderTagId` is equal to [ShaderTagId.none](Rendering.ShaderTagId-none.md).  
  
Additional resources: [DrawingSettings](Rendering.DrawingSettings.md), [RendererListParams](Rendering.RendererListParams.md).
