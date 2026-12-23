---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertySceneHandle.GetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertySceneHandle.GetFloat.html"
source_sha256: ec01e9d49de6efa176795fb0b825f6e33034e3f5b5abd94f6a16a25918f57896
---

# [PropertySceneHandle](Animations.PropertySceneHandle.md).GetFloat

## Declaration

```csharp
public float GetFloat(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) managing this handle. |

### Returns

**float**
The float property value.

### Description

Gets the float property value from an object in the Scene.

If the property is not a float, the method will throw an `InvalidOperationException`.
