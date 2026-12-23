---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineGlobalSettings.GetSettingsImplementingInterface.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineGlobalSettings.GetSettingsImplementingInterface.html"
source_sha256: 33ec1edf756f0980551d2721c0291cbe8e83703acb046b10825f8e9898cfbcce
---

# [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md).GetSettingsImplementingInterface

## Declaration

```csharp
protected bool GetSettingsImplementingInterface(out List<TSettingsInterfaceType> settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | A list of settings of type `TSettingsInterfaceType`. If none were found, the list is empty. |

### Returns

**bool**
Returns true if any settings of type `TSettingsInterfaceType` were found, false otherwise.

### Description

Get all settings for the currently active pipeline that implement `TSettingsInterfaceType`.
