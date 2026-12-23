---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertyStreamHandle.SetEntityId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertyStreamHandle.SetEntityId.html"
source_sha256: 0a86b73ada4d101cee1f11b6efbecec6bf41ee4f50e0378bd2ad4da6b9671ce9
---

# [PropertyStreamHandle](Animations.PropertyStreamHandle.md).SetEntityId

## Declaration

```csharp
public void SetEntityId(Animations.AnimationStream stream,
EntityId value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |
| value | The new EntityId property value. |

### Description

Sets the EntityId property value into a stream.

If the property is not an EntityId, the method will throw an `InvalidOperationException`.
