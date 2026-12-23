---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.BlendTree.AddChild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.BlendTree.AddChild.html"
source_sha256: 79604be16821d7790b92ae712854b146013f7f9abe8601845312d355ea40df9e
---

# [BlendTree](Animations.BlendTree.md).AddChild

## Declaration

```csharp
public void AddChild(Motion motion);
```

## Declaration

```csharp
public void AddChild(Motion motion,
Vector2 position);
```

## Declaration

```csharp
public void AddChild(Motion motion,
float threshold);
```

### Parameters

| Parameter | Description |
| --- | --- |
| motion | The motion to add as child. |
| position | The position of the child. When using 2D blend trees. |
| threshold | The threshold of the child. When using 1D blend trees. |

### Description

Utility function to add a child motion to a blend trees.

This function pushes an Undo operation.
