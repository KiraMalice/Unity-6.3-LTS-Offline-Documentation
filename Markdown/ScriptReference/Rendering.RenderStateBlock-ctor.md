---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderStateBlock-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderStateBlock-ctor.html"
source_sha256: b65123a361b538f2c96725bed0c2877ea0f614b644c55f964fc4a54289dc2a36
---

# RenderStateBlock Constructor

## Declaration

```csharp
public RenderStateBlock(Rendering.RenderStateMask mask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mask | Specifies which parts of the GPU's render state to override. |

### Description

Creates a new render state block with the specified mask.

All states are initialized to their default values.
