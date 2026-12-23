---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics-activeTier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics-activeTier.html"
source_sha256: 804852e5336e7b78ffb37fe99851eb1ffcf924ff718f489fe5938c96d471170f
---

# [Graphics](Graphics.md).activeTier

## Declaration

```csharp
public static Rendering.GraphicsTier activeTier;
```

### Description

The [GraphicsTier](Rendering.GraphicsTier.md) for the current device.

**Note:** Graphics tiers are only supported in the Built-in Render Pipeline.  
  
Unity auto-detects this value, and sets it during startup. This value determines which [TierSettings](Rendering.TierSettings.md) are in use, and which tier variants Unity loads when it loads shaders. Changing this value affects any subsequently loaded shaders. For more information, see [Graphics tiers](../Manual/graphics-tiers.md).  
  
Additional resources: [Graphics tiers](../Manual/graphics-tiers.md), [TierSettings](Rendering.TierSettings.md), [GraphicsTier](Rendering.GraphicsTier.md), [EditorGraphicsSettings.GetTierSettings](Rendering.EditorGraphicsSettings.GetTierSettings.md), [EditorGraphicsSettings.SetTierSettings](Rendering.EditorGraphicsSettings.SetTierSettings.md).
