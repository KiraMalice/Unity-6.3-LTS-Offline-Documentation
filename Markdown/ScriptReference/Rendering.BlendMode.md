---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BlendMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BlendMode.html"
source_sha256: 974bb2cd12eae602fe6b4ad9f23df57dca071e0150e9173f51da77b185f57e4f
---

# BlendMode

enumeration

## Declaration

```csharp

```

### Description

Blend mode for controlling the blending.

The blend mode is set separately for source and destination, and it controls the blend factor of each component going into the blend equation. It is also possible to set the blend mode for color and alpha components separately. Note: the blend modes are ignored if logical blend operations or advanced OpenGL blend operations are in use.

### Properties

| Property | Description |
| --- | --- |
| [Zero](Rendering.BlendMode.Zero.md) | Blend factor is (0, 0, 0, 0). |
| [One](Rendering.BlendMode.One.md) | Blend factor is (1, 1, 1, 1). |
| [DstColor](Rendering.BlendMode.DstColor.md) | Blend factor is (Rd, Gd, Bd, Ad). |
| [SrcColor](Rendering.BlendMode.SrcColor.md) | Blend factor is (Rs, Gs, Bs, As). |
| [OneMinusDstColor](Rendering.BlendMode.OneMinusDstColor.md) | Blend factor is (1 - Rd, 1 - Gd, 1 - Bd, 1 - Ad). |
| [SrcAlpha](Rendering.BlendMode.SrcAlpha.md) | Blend factor is (As, As, As, As). |
| [OneMinusSrcColor](Rendering.BlendMode.OneMinusSrcColor.md) | Blend factor is (1 - Rs, 1 - Gs, 1 - Bs, 1 - As). |
| [DstAlpha](Rendering.BlendMode.DstAlpha.md) | Blend factor is (Ad, Ad, Ad, Ad). |
| [OneMinusDstAlpha](Rendering.BlendMode.OneMinusDstAlpha.md) | Blend factor is (1 - Ad, 1 - Ad, 1 - Ad, 1 - Ad). |
| [SrcAlphaSaturate](Rendering.BlendMode.SrcAlphaSaturate.md) | Blend factor is (f, f, f, 1); where f = min(As, 1 - Ad). |
| [OneMinusSrcAlpha](Rendering.BlendMode.OneMinusSrcAlpha.md) | Blend factor is (1 - As, 1 - As, 1 - As, 1 - As). |
