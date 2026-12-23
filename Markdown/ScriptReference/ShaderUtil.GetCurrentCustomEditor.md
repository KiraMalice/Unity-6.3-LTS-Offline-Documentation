---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetCurrentCustomEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetCurrentCustomEditor.html"
source_sha256: 3c4e0f2b279d05226338bc487909f01d8e4d523784db1dc96786001dfd4aa692
---

# [ShaderUtil](ShaderUtil.md).GetCurrentCustomEditor

## Declaration

```csharp
public static string GetCurrentCustomEditor(Shader shader);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | The shader to obtain the custom editor. |

### Returns

**string**
The current custom editor full class name.

### Description

Gets the current custom editor for the shader you pass in.  
  
Depending on the render pipeline asset assigned in your Graphics Settings, the custom editor can change if the shader has a different custom editor for one or multiple render pipeline assets.
