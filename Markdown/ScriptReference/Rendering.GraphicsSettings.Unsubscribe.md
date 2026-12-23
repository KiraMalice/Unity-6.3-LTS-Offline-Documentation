---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings.Unsubscribe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings.Unsubscribe.html"
source_sha256: e2b4412d35865bb77647286aeda0fd309134b4157fa8ba839702b93378d169bc
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).Unsubscribe

## Declaration

```csharp
public static void Unsubscribe(Action<TChild,string> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The callback that is registered to listen to changes. |

### Description

Cancels any subscription to changes of properties of a settings object implemented with the [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) interface.
