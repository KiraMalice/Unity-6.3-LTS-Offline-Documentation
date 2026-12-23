---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.BlendTree.RemoveChild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.BlendTree.RemoveChild.html"
source_sha256: 8d6da6ab6fd07b3ddfc7f6469210b18e3358d408c6bde68a3f28d7ddde3ae558
---

# [BlendTree](Animations.BlendTree.md).RemoveChild

## Declaration

```csharp
public void RemoveChild(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the blend tree to remove. |

### Description

Utility function to remove the child of a blend tree.

If the blend tree is a sub asset of the blend tree, it will be deleted.
This function pushes an Undo operation.
