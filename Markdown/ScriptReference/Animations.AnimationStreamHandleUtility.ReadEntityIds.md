---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationStreamHandleUtility.ReadEntityIds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationStreamHandleUtility.ReadEntityIds.html"
source_sha256: 2767a3d4c7c34d39a829e0fc394ed73a831e08094bd13a896ebd8ea38026fc1c
---

# [AnimationStreamHandleUtility](Animations.AnimationStreamHandleUtility.md).ReadEntityIds

## Declaration

```csharp
public static void ReadEntityIds(Animations.AnimationStream stream,
NativeArray<PropertyStreamHandle> handles,
NativeArray<EntityId> buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The animation stream. |
| handles | The PropertyStreamHandle array to read from. |
| buffer | The buffer that stores EntityId values. |

### Description

Reads EntityId properties from the PropertyStreamHandle array (handles) and stores the EntityIds in the provided buffer. The buffer must have enough allocated space to store all values.
