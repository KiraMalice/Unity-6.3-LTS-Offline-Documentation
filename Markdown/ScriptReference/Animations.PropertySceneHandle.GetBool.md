---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertySceneHandle.GetBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertySceneHandle.GetBool.html"
source_sha256: d2260375e9df796379fdb9fa092a5446a3b6a2d0e68282884c48432b9d18aef7
---

# [PropertySceneHandle](Animations.PropertySceneHandle.md).GetBool

## Declaration

```csharp
public bool GetBool(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) managing this handle. |

### Returns

**bool**
The boolean property value.

### Description

Gets the boolean property value from an object in the Scene.

If the property is not a boolean, the method will throw an `InvalidOperationException`.
