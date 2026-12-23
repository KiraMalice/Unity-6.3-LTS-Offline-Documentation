---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationSceneHandleUtility.ReadEntityIds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationSceneHandleUtility.ReadEntityIds.html"
source_sha256: f9f8ee8fdec1f2be605b4e46250e33c1fdb31283d22e3bc96be60175204a5dfb
---

# [AnimationSceneHandleUtility](Animations.AnimationSceneHandleUtility.md).ReadEntityIds

## Declaration

```csharp
public static void ReadEntityIds(Animations.AnimationStream stream,
NativeArray<PropertySceneHandle> handles,
NativeArray<EntityId> buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The animation stream. |
| handles | The PropertySceneHandle array to read from. |
| buffer | The buffer that stores EntityId values. |

### Description

Reads EntityId properties from the PropertySceneHandle array (handles) and stores the EntityIds in the provided buffer. The buffer must have enough allocated space to store all values.
