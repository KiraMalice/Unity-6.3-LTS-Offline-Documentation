---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-shadowBias.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-shadowBias.html"
source_sha256: ca32c356b785166a7ed2fe648542f39ebfc280bd7499560a8dc1cbe2accaa59a
---

# [Light](Light.md).shadowBias

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public float shadowBias;
```

### Description

Shadow mapping constant bias.

Shadow caster surfaces are pushed by this world-space amount away from the light, to help prevent self-shadowing ("shadow acne") artifacts.  
  
Additional resources: [shadows](Light-shadows.md), [shadowNormalBias](Light-shadowNormalBias.md) properties.
