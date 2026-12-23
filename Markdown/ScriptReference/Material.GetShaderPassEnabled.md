---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetShaderPassEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetShaderPassEnabled.html"
source_sha256: 0559ea4d5e64ec6f465d14cc3b6b904d753353421952ad14d217c5f5212ec73b
---

# [Material](Material.md).GetShaderPassEnabled

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool GetShaderPassEnabled(string passName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| passName | Shader pass name (case insensitive). |

### Returns

**bool**
True if the Shader pass is enabled.

### Description

Checks whether a given Shader pass is enabled on this Material.

By default, all shader passes are enabled.
Note that this method only returns `false` if the pass has been explicitly disabled for this Material using
[SetShaderPassEnabled](Material.SetShaderPassEnabled.md). If a pass does not exist in the currently used Shader, but has not been disabled,
then the method still returns `true`.  
  
Additional resources: [SetShaderPassEnabled](Material.SetShaderPassEnabled.md), RenderLoop, [Shader pass tags](../Manual/SL-PassTags.md).
