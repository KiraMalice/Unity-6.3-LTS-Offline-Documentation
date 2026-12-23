---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertyStreamHandle.GetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertyStreamHandle.GetFloat.html"
source_sha256: 8a510b995f9f6af1d35ca736258b8d08dcf9ee1ac1ec24f644ff92c43efe0742
---

# [PropertyStreamHandle](Animations.PropertyStreamHandle.md).GetFloat

## Declaration

```csharp
public float GetFloat(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |

### Returns

**float**
The float property value.

### Description

Gets the float property value from a stream.

If the property is not a float, the method will throw an `InvalidOperationException`.
