---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PickingIncludeExcludeEntityIdList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PickingIncludeExcludeEntityIdList.html"
source_sha256: 46f57dcfb12933fa5e36dd2ecfe979b0746888ec31ca0470edd1c7025201a137
---

# PickingIncludeExcludeEntityIdList

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Represents a list of Unity Object and [DOTS Entity](https://docs.unity3d.com/Packages/com.unity.entities@latest/index.html?subfolder=/manual/ecs_entities.html) IDs that picking algorithms can either consider or discard.

### Properties

| Property | Description |
| --- | --- |
| [ExcludeEntities](PickingIncludeExcludeEntityIdList.ExcludeEntities.md) | An array of DOTS Entity IDs that the picking algorithm doesn't consider when it selects the nearest object. |
| [ExcludeRenderers](PickingIncludeExcludeEntityIdList.ExcludeRenderers.md) | An array of GameObjects that the picking algorithm doesn't consider when it selects the nearest object. |
| [IncludeEntities](PickingIncludeExcludeEntityIdList.IncludeEntities.md) | An array of DOTS Entity IDs that the picking algorithm exclusively considers when it selects the nearest object. If this is null, Unity considers all DOTS Entities in open scenes for selection. |
| [IncludeRenderers](PickingIncludeExcludeEntityIdList.IncludeRenderers.md) | An array of GameObjects that the picking algorithm exclusively considers when it selects the nearest object. If this is null, Unity considers all GameObjects in open scenes for selection. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PickingIncludeExcludeEntityIdList](PickingIncludeExcludeEntityIdList-ctor.md) | Construct a PickingIncludeExcludeEntityIdList. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](PickingIncludeExcludeEntityIdList.Dispose.md) | Dispose all the Unity.Collections.NativeArray inside the struct. |
