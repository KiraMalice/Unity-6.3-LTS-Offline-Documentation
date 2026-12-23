---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BuiltinShaderDefine.UNITY_HARDWARE_TIER3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BuiltinShaderDefine.UNITY_HARDWARE_TIER3.html"
source_sha256: 5c7d4ca2fb972fa61b9cf3a2ab1bab24d702ef6fb2ca70a84dd9f2f1d5d02a87
---

# [BuiltinShaderDefine](Rendering.BuiltinShaderDefine.md).UNITY\_HARDWARE\_TIER3

## Declaration

```csharp

```

### Description

UNITY\_HARDWARE\_TIER3 is set when compiling shaders for [GraphicsTier.Tier3](Rendering.GraphicsTier.Tier3.md).

**Note:** Graphics tiers are only supported in the Built-in Render Pipeline.  
  
Unity generates tier shader variants if your shader source code includes `#pragma hardware_tier_variants`, or if the Tier settings for your project are not all identical.  
  
For more information on Graphics tiers and shader variants, see [Graphics tiers](../Manual/graphics-tiers.md).  
  
Additional resources: [Graphics tiers](../Manual/graphics-tiers.md), [TierSettings](Rendering.TierSettings.md) [GraphicsTier](Rendering.GraphicsTier.md), [Graphics.activeTier](Graphics-activeTier.md), [EditorGraphicsSettings.GetTierSettings](Rendering.EditorGraphicsSettings.GetTierSettings.md), [EditorGraphicsSettings.SetTierSettings](Rendering.EditorGraphicsSettings.SetTierSettings.md).
