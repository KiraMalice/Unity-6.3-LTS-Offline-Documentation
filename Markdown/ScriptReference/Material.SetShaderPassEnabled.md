---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetShaderPassEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetShaderPassEnabled.html"
source_sha256: d87356ae1a28435ac3838c7f8472fc8f1c748598b4546e3ecc769904187cdbfb
---

# [Material](Material.md).SetShaderPassEnabled

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetShaderPassEnabled(string passName,
bool enabled);
```

### Parameters

| Parameter | Description |
| --- | --- |
| passName | Shader pass name (case insensitive). |
| enabled | Flag indicating whether this Shader pass should be enabled. |

### Description

Enables or disables a Shader pass on a per-Material level.

By default, all Shader passes are enabled. This function allows a Material to treat a specific Shader pass (as indicated by LightMode pass tag)
as if it does not exist in the Shader. For example, if the Shader has a "refraction" pass but you only want to enable it on Materials that have
a refraction Texture assigned, pass "refraction" as `passName` and false for `enabled` for Materials without a refraction Texture assigned.  
  
Additional resources: [GetShaderPassEnabled](Material.GetShaderPassEnabled.md), RenderLoop, [Shader pass tags](../Manual/SL-PassTags.md).
