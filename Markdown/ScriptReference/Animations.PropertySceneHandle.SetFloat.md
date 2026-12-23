---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertySceneHandle.SetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertySceneHandle.SetFloat.html"
source_sha256: 2cd6a5eca3fa07f3085fef0eb32f1bf717af7a403bcf4daf22e46741ebe6639b
---

**Removed**

# [PropertySceneHandle](Animations.PropertySceneHandle.md).SetFloat

## Declaration

```csharp
Obsolete 


public void SetFloat(Animations.AnimationStream stream,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) managing this handle. |
| value | The new float property value. |

### Description

Sets the float property value to an object in the Scene.

If the property is not a float, the method will throw an `InvalidOperationException`.
