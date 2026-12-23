---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertyStreamHandle.SetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertyStreamHandle.SetInt.html"
source_sha256: b92cd18aba4a6669bfa2cc76d784570faa3ebc364db3cd29fe1a9137c0a27088
---

# [PropertyStreamHandle](Animations.PropertyStreamHandle.md).SetInt

## Declaration

```csharp
public void SetInt(Animations.AnimationStream stream,
int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |
| value | The new integer property value. |

### Description

Sets the integer property value into a stream.

If the property is not an integer, the method will throw an `InvalidOperationException`.
