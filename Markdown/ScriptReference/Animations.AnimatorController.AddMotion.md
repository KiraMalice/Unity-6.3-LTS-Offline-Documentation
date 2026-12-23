---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorController.AddMotion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorController.AddMotion.html"
source_sha256: b951258d262160e933d422b233a53083d0c14d4f82b828706234d3f84213e523
---

# [AnimatorController](Animations.AnimatorController.md).AddMotion

## Declaration

```csharp
public Animations.AnimatorState AddMotion(Motion motion);
```

## Declaration

```csharp
public Animations.AnimatorState AddMotion(Motion motion,
int layerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| motion | The Motion that will be in the AnimatorState. |
| layerIndex | The layer where the Motion will be added. |

### Description

Utility function that creates a new state with the motion in it.

The state asset that is created is added as a sub asset of the state machine to which it is added.
This function pushes an Undo operation.
