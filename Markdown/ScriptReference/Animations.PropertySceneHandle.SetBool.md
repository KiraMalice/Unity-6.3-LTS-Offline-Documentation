---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertySceneHandle.SetBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertySceneHandle.SetBool.html"
source_sha256: f51d71688c7a2f8a1a4b4dede3ab31bf9d7bca4a55906b15d8a3153ef5c152b6
---

**Removed**

# [PropertySceneHandle](Animations.PropertySceneHandle.md).SetBool

## Declaration

```csharp
Obsolete 


public void SetBool(Animations.AnimationStream stream,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) managing this handle. |
| value | The new boolean property value. |

### Description

Sets the boolean property value to an object in the Scene.

If the property is not a boolean, the method will throw an `InvalidOperationException`.
