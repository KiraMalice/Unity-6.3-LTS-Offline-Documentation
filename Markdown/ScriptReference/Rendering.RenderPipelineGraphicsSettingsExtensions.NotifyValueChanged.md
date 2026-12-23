---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineGraphicsSettingsExtensions.NotifyValueChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineGraphicsSettingsExtensions.NotifyValueChanged.html"
source_sha256: e186299348ae6566ff49c5ce29738d42d6052eefa97f46016fa10451b2e021fe
---

# [RenderPipelineGraphicsSettingsExtensions](Rendering.RenderPipelineGraphicsSettingsExtensions.md).NotifyValueChanged

## Declaration

```csharp
public static void NotifyValueChanged(Rendering.IRenderPipelineGraphicsSettings settings,
string propertyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | The settings where to notify. |
| propertyName | The name of the changed field. |

### Description

Manually throw a notification event for your [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md).
