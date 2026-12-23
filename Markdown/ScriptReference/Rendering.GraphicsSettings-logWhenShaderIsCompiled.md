---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings-logWhenShaderIsCompiled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings-logWhenShaderIsCompiled.html"
source_sha256: e6ed1f8798e1ac93f08e0fe89b1e71273b5ad682cb816c5b9b50d9aacf1be22a
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).logWhenShaderIsCompiled

## Declaration

```csharp
public static bool logWhenShaderIsCompiled;
```

### Description

If this is true, a log entry is made each time a shader is compiled at application runtime.

Setting this property allows the application to turn shader compilation logging on or off at application runtime. Each log entry contains the following: shader name, pass name, shader stage and enabled keywords, if any. Note: this option has no effect in release builds.
