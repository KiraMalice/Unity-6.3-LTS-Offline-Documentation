---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorGraphicsSettings.GetRenderPipelineSettingsFromInterface.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorGraphicsSettings.GetRenderPipelineSettingsFromInterface.html"
source_sha256: 198b93b028f1c58d1e265d0147efdf7529d214bb81e3af02046cc4f172cd6bff
---

# [EditorGraphicsSettings](Rendering.EditorGraphicsSettings.md).GetRenderPipelineSettingsFromInterface

## Declaration

```csharp
public static TSettingsInterfaceType[] GetRenderPipelineSettingsFromInterface();
```

### Returns

**TSettingsInterfaceType[]**
Returns an array of settings of type `TSettingsInterfaceType`. If none were found, the array is empty.

### Description

Get all settings for the currently active pipeline that implement `TSettingsInterfaceType` .
