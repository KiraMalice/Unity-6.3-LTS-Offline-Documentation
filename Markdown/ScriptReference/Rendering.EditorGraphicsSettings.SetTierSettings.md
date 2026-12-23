---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorGraphicsSettings.SetTierSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorGraphicsSettings.SetTierSettings.html"
source_sha256: f5e4a1bd075902c3b24ae00b0ee7acb8f414341dfc3dee57ae02feecffb041bc
---

# [EditorGraphicsSettings](Rendering.EditorGraphicsSettings.md).SetTierSettings

## Declaration

```csharp
public static void SetTierSettings(Build.NamedBuildTarget target,
Rendering.GraphicsTier tier,
Rendering.TierSettings settings);
```

## Declaration

```csharp
public static void SetTierSettings(BuildTargetGroup target,
Rendering.GraphicsTier tier,
Rendering.TierSettings settings);
```

### Description

Set the [TierSettings](Rendering.TierSettings.md) for a given build target and [graphics tier](../Manual/graphics-tiers.md).

**Note:** Graphics tiers and tier settings are only supported in the Built-in Render Pipeline.  
  
If you change the [TierSettings](Rendering.TierSettings.md) for the active build target, Unity reloads the shaders so you can see the results immediately.  
  
Additional resources: [Graphics tiers](../Manual/graphics-tiers.md), [GraphicsTier](Rendering.GraphicsTier.md), [TierSettings](Rendering.TierSettings.md).
