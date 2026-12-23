---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorGraphicsSettings.GetShaderSettingsForPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorGraphicsSettings.GetShaderSettingsForPlatform.html"
source_sha256: c89587a82037b75b7d0cc7e17e1fd051b34f059f7771860d898bb2102ee043fb
---

**Removed**

# [EditorGraphicsSettings](Rendering.EditorGraphicsSettings.md).GetShaderSettingsForPlatform

## Declaration

```csharp
Obsolete 


public static PlatformShaderSettings GetShaderSettingsForPlatform(BuildTargetGroup target,
ShaderHardwareTier tier);
```

### Description

Will return PlatformShaderSettings for given platform and shader hardware tier.

This method is deprecated. Please use [EditorGraphicsSettings.GetTierSettings](Rendering.EditorGraphicsSettings.GetTierSettings.md).
