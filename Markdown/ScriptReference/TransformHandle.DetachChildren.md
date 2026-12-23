---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.DetachChildren.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.DetachChildren.html"
source_sha256: 23942865d18aa2856e835ca5586ac7c92f36704e9cf563db311daf71c3de750f
---

# [TransformHandle](TransformHandle.md).DetachChildren

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public void DetachChildren();
```

### Description

Unparents all of the target object's children.

Each immediate child is moved to the root-level, preserving their internal hierarchies. This is useful if you want to destroy the root of a hierarchy without destroying the children, and is more efficient than unparenting each child individually.  
  
Additional resources: [TransformHandle.parent](TransformHandle-parent.md) to detach/change the parent of a single transform.
