---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorGraphicsSettings.TryGetRenderPipelineSettingsFromInterface.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorGraphicsSettings.TryGetRenderPipelineSettingsFromInterface.html"
source_sha256: 715725fd402aa16ab0774ad09f4af918027e5c73cc2e3035a4cbbb2d2db15ace
---

# [EditorGraphicsSettings](Rendering.EditorGraphicsSettings.md).TryGetRenderPipelineSettingsFromInterface

## Declaration

```csharp
public static bool TryGetRenderPipelineSettingsFromInterface(out TSettingsInterfaceType[] settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | The array of the settings objects of type `TSettingsInterfaceType` if found, or `null`. |

### Returns

**bool**
True if any settings of type `TSettings` are available for the active Render Pipeline.

### Description

Retrieves the array of the settings objects of type `TSettingsInterfaceType` for the active Render Pipeline if they are registered.
