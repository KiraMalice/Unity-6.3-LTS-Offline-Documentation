---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertyStreamHandle.GetBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertyStreamHandle.GetBool.html"
source_sha256: 0383fe2277952f61c39b056352f73d767e1771f35430b482b2e32a78eed6945d
---

# [PropertyStreamHandle](Animations.PropertyStreamHandle.md).GetBool

## Declaration

```csharp
public bool GetBool(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |

### Returns

**bool**
The boolean property value.

### Description

Gets the boolean property value from a stream.

If the property is not a boolean, the method will throw an `InvalidOperationException`.
