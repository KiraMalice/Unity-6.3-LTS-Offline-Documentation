---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorGraphicsSettings.GetTierSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorGraphicsSettings.GetTierSettings.html"
source_sha256: cf0b007e04f59b0193a77a966c83a9eef841b2e07d9cd883e97cc345058ac19c
---

# [EditorGraphicsSettings](Rendering.EditorGraphicsSettings.md).GetTierSettings

## Declaration

```csharp
public static Rendering.TierSettings GetTierSettings(Build.NamedBuildTarget target,
Rendering.GraphicsTier tier);
```

## Declaration

```csharp
public static Rendering.TierSettings GetTierSettings(BuildTargetGroup target,
Rendering.GraphicsTier tier);
```

### Description

Returns [TierSettings](Rendering.TierSettings.md) for a given build target and [graphics tier](../Manual/graphics-tiers.md).

**Note:** Graphics tiers and tier settings are only supported in the Built-in Render Pipeline.  
  
Additional resources: [Graphics tiers](../Manual/graphics-tiers.md), [GraphicsTier](Rendering.GraphicsTier.md), [TierSettings](Rendering.TierSettings.md).
