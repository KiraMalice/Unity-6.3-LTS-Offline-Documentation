---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.GraphicsAPIConstraintAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.GraphicsAPIConstraintAttribute-ctor.html"
source_sha256: f09e2c165e43f1433ecb066785b2b7ed2967dad24d8979b102c4041f5e33b129
---

# GraphicsAPIConstraintAttribute Constructor

## Declaration

```csharp
public GraphicsAPIConstraintAttribute(bool negate,
params GraphicsDeviceType[] graphicsDeviceTypes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| negate | Set to `true` to enable filter attributes when the graphics API doesn't match any of the `graphicsDeviceTypes`. |
| graphicsDeviceTypes | The array of graphics APIs to match to. |

### Description

Enable or disable shader keyword filter attributes based on the graphics API.

Unity enables filter attributes if the current build target matches any of the `graphicsDeviceTypes`.
