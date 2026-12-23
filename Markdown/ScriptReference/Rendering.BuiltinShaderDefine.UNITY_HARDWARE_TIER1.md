---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BuiltinShaderDefine.UNITY_HARDWARE_TIER1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BuiltinShaderDefine.UNITY_HARDWARE_TIER1.html"
source_sha256: b11d801411ccb49e5940df720f18ea952c0305bc1f07b910af50cf1bfbd8627d
---

# [BuiltinShaderDefine](Rendering.BuiltinShaderDefine.md).UNITY\_HARDWARE\_TIER1

## Declaration

```csharp

```

### Description

UNITY\_HARDWARE\_TIER1 is set when compiling shaders for [GraphicsTier.Tier1](Rendering.GraphicsTier.Tier1.md).

**Note:** Graphics tiers are only supported in the Built-in Render Pipeline.  
  
Unity generates tier shader variants if your shader source code includes `#pragma hardware_tier_variants`, or if the Tier settings for your project are not all identical.  
  
For more information on Graphics tiers and shader variants, see [Graphics tiers](../Manual/graphics-tiers.md).  
  
Additional resources: [Graphics tiers](../Manual/graphics-tiers.md), [TierSettings](Rendering.TierSettings.md) [GraphicsTier](Rendering.GraphicsTier.md), [Graphics.activeTier](Graphics-activeTier.md), [EditorGraphicsSettings.GetTierSettings](Rendering.EditorGraphicsSettings.GetTierSettings.md), [EditorGraphicsSettings.SetTierSettings](Rendering.EditorGraphicsSettings.SetTierSettings.md).
