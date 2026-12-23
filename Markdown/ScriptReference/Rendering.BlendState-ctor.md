---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BlendState-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BlendState-ctor.html"
source_sha256: f1e11f0bfbac58aa5da594aa0489c01a1ea63eb96f5010c5db96251431290114
---

# BlendState Constructor

## Declaration

```csharp
public BlendState(bool separateMRTBlend,
bool alphaToMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| separateMRTBlend | Determines whether each render target uses a separate blend state. |
| alphaToMask | Turns on alpha-to-coverage. |

### Description

Creates a new blend state with the specified values.

All blend states are initialized to [RenderTargetBlendState.defaultValue](Rendering.RenderTargetBlendState-defaultValue.md).
