---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertyStreamHandle.SetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertyStreamHandle.SetFloat.html"
source_sha256: 25233df2dd0089c74b1e43055001e8ac3bc05bf01e07277d8d2321cbb9ac6353
---

# [PropertyStreamHandle](Animations.PropertyStreamHandle.md).SetFloat

## Declaration

```csharp
public void SetFloat(Animations.AnimationStream stream,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |
| value | The new float property value. |

### Description

Sets the float property value into a stream.

If the property is not a float, the method will throw an `InvalidOperationException`.
