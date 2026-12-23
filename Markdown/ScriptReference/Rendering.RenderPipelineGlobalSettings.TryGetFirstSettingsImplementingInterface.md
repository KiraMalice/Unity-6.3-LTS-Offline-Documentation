---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineGlobalSettings.TryGetFirstSettingsImplementingInterface.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineGlobalSettings.TryGetFirstSettingsImplementingInterface.html"
source_sha256: 66c1b13da0808e0123fd4bb1226b0d16363e0cbb992909e0644cedc5a8234847
---

# [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md).TryGetFirstSettingsImplementingInterface

## Declaration

```csharp
protected bool TryGetFirstSettingsImplementingInterface(out TSettingsInterfaceType settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | Get the first settings for the currently active pipeline that implements `TSettingsInterfaceType`, or `null` if none were found. |

### Returns

**bool**
Returns true if a setting of type `TSettingsInterfaceType` were found, false otherwise.

### Description

Try to get the first settings that implements `TSettingsInterfaceType`.
