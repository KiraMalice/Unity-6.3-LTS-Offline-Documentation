---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.BlendTreeType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.BlendTreeType.html"
source_sha256: 63bfde77262fe1245cd8025701dd5ce1f53ed46475dfd2c550637ff2e6c9bc73
---

# BlendTreeType

enumeration

## Declaration

```csharp

```

### Description

The type of blending algorithm that the blend tree uses.

### Properties

| Property | Description |
| --- | --- |
| [Simple1D](Animations.BlendTreeType.Simple1D.md) | Basic blending using a single parameter. |
| [SimpleDirectional2D](Animations.BlendTreeType.SimpleDirectional2D.md) | Best used when your motions represent different directions, such as "walk forward", "walk backward", "walk left", and "walk right", or "aim up", "aim down", "aim left", and "aim right". |
| [FreeformDirectional2D](Animations.BlendTreeType.FreeformDirectional2D.md) | This blend type is used when your motions represent different directions, however you can have multiple motions in the same direction, for example "walk forward" and "run forward". |
| [FreeformCartesian2D](Animations.BlendTreeType.FreeformCartesian2D.md) | Best used when your motions do not represent different directions. |
| [Direct](Animations.BlendTreeType.Direct.md) | Direct control of blending weight for each node. |
