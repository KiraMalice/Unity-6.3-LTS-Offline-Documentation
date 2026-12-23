---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.ApplyRulesIfGraphicsAPIAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.ApplyRulesIfGraphicsAPIAttribute-ctor.html"
source_sha256: 6d2e637aab47f55c7cb06c84c72e969faefebcce42b6f555d9cb8105d204c507
---

# ApplyRulesIfGraphicsAPIAttribute Constructor

## Declaration

```csharp
public ApplyRulesIfGraphicsAPIAttribute(params GraphicsDeviceType[] graphicsDeviceTypes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graphicsDeviceTypes | The array of graphics APIs to match to. |

### Description

Enable or disable shader keyword filter attributes based on the graphics API.

Unity enables filter attributes if the current build target matches any of the `graphicsDeviceTypes`.
