---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Experimental.IValueAnimation.Recycle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Experimental.IValueAnimation.Recycle.html"
source_sha256: 13b96326796d77e31fa49c2a213fbafcc7588906c7fc72564acb9417a79e8f52
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [IValueAnimation](UIElements.Experimental.IValueAnimation.md).Recycle

## Declaration

```csharp
public void Recycle();
```

### Description

Returns this animation object into its object pool.

Keeping a reference to the animation object afterwards could lead to unspecified behaviour.
