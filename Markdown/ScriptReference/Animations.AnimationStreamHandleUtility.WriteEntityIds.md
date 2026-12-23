---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationStreamHandleUtility.WriteEntityIds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationStreamHandleUtility.WriteEntityIds.html"
source_sha256: 4e8bd45ea8fbea26a674cef814d7bf6f3fdd44af3e8559ac640993988b2d0e45
---

# [AnimationStreamHandleUtility](Animations.AnimationStreamHandleUtility.md).WriteEntityIds

## Declaration

```csharp
public static void WriteEntityIds(Animations.AnimationStream stream,
NativeArray<PropertyStreamHandle> handles,
NativeArray<EntityId> buffer,
bool useMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The animation stream. |
| handles | The PropertyStreamHandle array to write to. |
| buffer | The buffer of EntityId properties. |
| useMask | Set to true to write new values if the matching stream handles have not already been modified. |

### Description

Write EntityIds from buffer to property stream handles.
