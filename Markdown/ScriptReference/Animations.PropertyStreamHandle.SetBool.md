---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertyStreamHandle.SetBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertyStreamHandle.SetBool.html"
source_sha256: 982ee4f73e1c97b0bc1ac57e0582a4f79bf5b0cb579ddf1738065996ac9a5277
---

# [PropertyStreamHandle](Animations.PropertyStreamHandle.md).SetBool

## Declaration

```csharp
public void SetBool(Animations.AnimationStream stream,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |
| value | The new boolean property value. |

### Description

Sets the boolean property value into a stream.

If the property is not a boolean, the method will throw an `InvalidOperationException`.
