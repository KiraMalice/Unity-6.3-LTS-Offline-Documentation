---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetTemplateCustomValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetTemplateCustomValue.html"
source_sha256: bd0de36755cc07a2147817eeb11cdc9e3edd522d1522ce05cfe3d494791fe6f3
---

# [PlayerSettings](PlayerSettings.md).SetTemplateCustomValue

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetTemplateCustomValue(string name,
string value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the variable. |
| value | Value of the custom template variable. |

### Description

Sets a value of a custom template variable.

During the build process, custom variables in user templates are set to the values supplied by the Editor. User templates are available on the WebGL platform.  
  
Additional resources: [GetTemplateCustomValue](PlayerSettings.GetTemplateCustomValue.md).
