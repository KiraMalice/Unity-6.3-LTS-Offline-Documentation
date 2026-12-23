---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertySceneHandle.GetEntityId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertySceneHandle.GetEntityId.html"
source_sha256: 4f8c97b1736f0464137854354f202da1f527e17423ec0b859740ceb6cb7e5bb2
---

# [PropertySceneHandle](Animations.PropertySceneHandle.md).GetEntityId

## Declaration

```csharp
public EntityId GetEntityId(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) managing this handle. |

### Returns

**EntityId**
The EntityId property value.

### Description

Gets the EntityId property value from an object in the Scene.

If the property is not an EntityId, the method will throw an `InvalidOperationException`.
