---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorGraphicsSettings.TryGetFirstRenderPipelineSettingsFromInterface.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorGraphicsSettings.TryGetFirstRenderPipelineSettingsFromInterface.html"
source_sha256: ca2fdfe5d7fc32f37ed765ff28bc8c282d9029af1f6541199c317946265c88b6
---

# [EditorGraphicsSettings](Rendering.EditorGraphicsSettings.md).TryGetFirstRenderPipelineSettingsFromInterface

## Declaration

```csharp
public static bool TryGetFirstRenderPipelineSettingsFromInterface(out TSettingsInterfaceType settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | The settings object of type `TSettingsInterfaceType` if found, or `null`. |

### Returns

**bool**
True if a setting implementing `TSettingsInterfaceType` was found, false otherwise.

### Description

Get the first settings for the currently active pipeline that implements `TSettingsInterfaceType` .
