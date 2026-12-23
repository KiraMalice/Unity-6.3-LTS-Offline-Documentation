---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.ApplyRulesIfNotGraphicsAPIAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.ApplyRulesIfNotGraphicsAPIAttribute-ctor.html"
source_sha256: 7317a1f88555d7f799a556302a7641890b2a225adecec01ad15855e85975a931
---

# ApplyRulesIfNotGraphicsAPIAttribute Constructor

## Declaration

```csharp
public ApplyRulesIfNotGraphicsAPIAttribute(params GraphicsDeviceType[] graphicsDeviceTypes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graphicsDeviceTypes | The array of graphics APIs to match to. |

### Description

Enable or disable shader keyword filter attributes based on the graphics API.

Unity enables filter attributes if the current build target doesn't match any of the `graphicsDeviceTypes`.
