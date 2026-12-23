---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertyStreamHandle.GetEntityId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertyStreamHandle.GetEntityId.html"
source_sha256: 9c77c282ba7dc63b974b4a4c2fd485170801d18be922276d986325c6e0a4128e
---

# [PropertyStreamHandle](Animations.PropertyStreamHandle.md).GetEntityId

## Declaration

```csharp
public EntityId GetEntityId(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |

### Returns

**EntityId**
The EntityId property value.

### Description

Gets the EntityId property value from a stream.

If the property is not an EntityId, the method will throw an `InvalidOperationException`.
