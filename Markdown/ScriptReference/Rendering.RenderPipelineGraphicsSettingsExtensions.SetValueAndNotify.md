---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineGraphicsSettingsExtensions.SetValueAndNotify.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineGraphicsSettingsExtensions.SetValueAndNotify.html"
source_sha256: f995328a88b89a0f6096dc0e9beba0da3e612c0948bfe170de6befbb6e55f6de
---

# [RenderPipelineGraphicsSettingsExtensions](Rendering.RenderPipelineGraphicsSettingsExtensions.md).SetValueAndNotify

## Declaration

```csharp
public static void SetValueAndNotify(Rendering.IRenderPipelineGraphicsSettings settings,
ref T currentPropertyValue,
T newValue,
string propertyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | The <see cref="IRenderPipelineGraphicsSettings"/> instance that contains the property. |
| currentPropertyValue | The current value. |
| newValue | The new value. |
| propertyName | The property name. It can be inferred automatically. |

### Description

Sets the value of a given property. If the new value is different from the previous one, the method raises a notification of the change.
