---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorController.CreateBlendTreeInController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorController.CreateBlendTreeInController.html"
source_sha256: c694cbfe2eb0fb0d450d797ad17fd2e1bd8b6b4a3c6e4a50e16adfac1cd40f67
---

# [AnimatorController](Animations.AnimatorController.md).CreateBlendTreeInController

## Declaration

```csharp
public Animations.AnimatorState CreateBlendTreeInController(string name,
out Animations.BlendTree tree);
```

## Declaration

```csharp
public Animations.AnimatorState CreateBlendTreeInController(string name,
out Animations.BlendTree tree,
int layerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the BlendTree. |
| tree | The created BlendTree. |
| layerIndex | The index where the BlendTree will be created. |

### Description

Creates a BlendTree in a new AnimatorState.

The BlendTree will be a sub asset of the AnimatorController.
This function pushes an Undo operation.
