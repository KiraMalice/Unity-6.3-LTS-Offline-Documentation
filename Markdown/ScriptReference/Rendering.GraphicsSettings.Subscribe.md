---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings.Subscribe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings.Subscribe.html"
source_sha256: 10b12602a52cc514420e2eb955e3321e6c488e1aa2714715b42e469935692816
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).Subscribe

## Declaration

```csharp
public static void Subscribe(Action<TChild,string> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The callback to execute when a property in the asset is modified. |

### Description

Subscribe to changes of properties in the [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md).
