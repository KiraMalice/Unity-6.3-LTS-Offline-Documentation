---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderGUI.OnGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderGUI.OnGUI.html"
source_sha256: 48d9e13188b362563f29662f751d196d4432b7d7bcd2fb7f09f967110cb7f4ff
---

# [ShaderGUI](ShaderGUI.md).OnGUI

## Declaration

```csharp
public void OnGUI(MaterialEditor materialEditor,
MaterialProperty[] properties);
```

### Parameters

| Parameter | Description |
| --- | --- |
| materialEditor | The MaterialEditor that are calling this OnGUI (the 'owner'). |
| properties | Material properties of the current selected shader. |

### Description

To define a custom shader GUI use the methods of **materialEditor** to render controls for the **properties** array.
