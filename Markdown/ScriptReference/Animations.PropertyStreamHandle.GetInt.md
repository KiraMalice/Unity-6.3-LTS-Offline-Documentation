---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertyStreamHandle.GetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertyStreamHandle.GetInt.html"
source_sha256: 96316892970af9066238935e26649c9600cdaded371aa4fbab4973247501c654
---

# [PropertyStreamHandle](Animations.PropertyStreamHandle.md).GetInt

## Declaration

```csharp
public int GetInt(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |

### Returns

**int**
The integer property value.

### Description

Gets the integer property value from a stream.

If the property is not an integer, the method will throw an `InvalidOperationException`.
