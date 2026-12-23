---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObjectUtility.SetParentAndAlign.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObjectUtility.SetParentAndAlign.html"
source_sha256: 64411bdbf0c006f6292e8d5f33e44d8bae51719e2b2dd72b6f46a683d6a6a214
---

# [GameObjectUtility](GameObjectUtility.md).SetParentAndAlign

## Declaration

```csharp
public static void SetParentAndAlign(GameObject child,
GameObject parent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| child | The GameObject that should have a new parent set. |
| parent | The GameObject that the child should get as a parent and have position and layer copied from. If null, this function does nothing. |

### Description

Sets the parent and gives the child the same layer and position.

This is intended as a utility function when creating custom GameObjects with a [MenuItem](MenuItem.md) in the "GameObject/" menu. When using the context click menu to create new GameObjects in the Scene hierarchy, the newly created GameObjects should be parented to the clicked GameObject, which is passed in as [MenuCommand.context](MenuCommand-context.md). Calling this method ensures this behavior in the case of a context click while doing nothing if the context is null (see example on the [MenuItem](MenuItem.md) docs).
