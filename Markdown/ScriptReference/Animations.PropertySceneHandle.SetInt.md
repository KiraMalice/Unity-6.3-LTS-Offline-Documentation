---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertySceneHandle.SetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertySceneHandle.SetInt.html"
source_sha256: 0f7876194310c3195ab8a1143cc0c20248f7dbb1e2c15ba32f92e2c5a0b7620f
---

**Removed**

# [PropertySceneHandle](Animations.PropertySceneHandle.md).SetInt

## Declaration

```csharp
Obsolete 


public void SetInt(Animations.AnimationStream stream,
int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) managing this handle. |
| value | The new integer property value. |

### Description

Sets the integer property value to an object in the Scene.

If the property is not an integer, the method will throw an `InvalidOperationException`.
