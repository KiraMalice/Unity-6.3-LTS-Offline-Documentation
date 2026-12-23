---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetTemplateCustomValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetTemplateCustomValue.html"
source_sha256: 946d71fa34420df589e51daeb0030678eb6f18a8bdb171e109b3f625dc9306ab
---

# [PlayerSettings](PlayerSettings.md).GetTemplateCustomValue

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static string GetTemplateCustomValue(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the variable. |

### Returns

**string**
The current value of the custom template variable.

### Description

Returns a value of a custom template variable.

During the build process, custom variables in user templates are set to the values supplied by the Editor. User templates are available on the WebGL platform.  
  
Additional resources: [SetTemplateCustomValue](PlayerSettings.SetTemplateCustomValue.md).
