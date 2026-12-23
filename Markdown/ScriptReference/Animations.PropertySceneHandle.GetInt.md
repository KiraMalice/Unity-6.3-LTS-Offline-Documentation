---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertySceneHandle.GetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertySceneHandle.GetInt.html"
source_sha256: 97e7f018b0e34188441a77375f7af880304e62a93597ed42166a4152cb49f236
---

# [PropertySceneHandle](Animations.PropertySceneHandle.md).GetInt

## Declaration

```csharp
public int GetInt(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) managing this handle. |

### Returns

**int**
The integer property value.

### Description

Gets the integer property value from an object in the Scene.

If the property is not an integer, the method will throw an `InvalidOperationException`.
