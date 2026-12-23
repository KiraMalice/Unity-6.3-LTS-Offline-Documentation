---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.BlendTree.CreateBlendTreeChild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.BlendTree.CreateBlendTreeChild.html"
source_sha256: a3a356af3ee64abcbe6a10bc7a71ff8a8bf99dfc1ac5a1159ec0759df506faf7
---

# [BlendTree](Animations.BlendTree.md).CreateBlendTreeChild

## Declaration

```csharp
public Animations.BlendTree CreateBlendTreeChild(float threshold);
```

## Declaration

```csharp
public Animations.BlendTree CreateBlendTreeChild(Vector2 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position of the child. When using 2D blend trees. |
| threshold | The threshold of the child. When using 1D blend trees. |

### Description

Utility function to add a child blend tree to a blend tree.

The blend tree asset that is created is added as a sub asset of the blend tree.
This function pushes an Undo operation.
