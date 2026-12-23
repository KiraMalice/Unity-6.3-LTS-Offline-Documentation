---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BlendState-separateMRTBlendStates.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BlendState-separateMRTBlendStates.html"
source_sha256: 0e9fece5ee8e5bcbcad0bf88f83d5fe7633f49895b89e50176e9dbd88c0f907a
---

# [BlendState](Rendering.BlendState.md).separateMRTBlendStates

## Declaration

```csharp
public bool separateMRTBlendStates;
```

### Description

Determines whether each render target uses a separate blend state.

If `false`, all render targets use [blendState0](Rendering.BlendState-blendState0.md). Otherwise render target 0 uses [blendState0](Rendering.BlendState-blendState0.md), render target 1 uses [blendState1](Rendering.BlendState-blendState1.md) etc.
