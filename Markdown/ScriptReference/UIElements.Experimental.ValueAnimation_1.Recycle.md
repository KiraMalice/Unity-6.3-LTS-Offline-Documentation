---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Experimental.ValueAnimation_1.Recycle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Experimental.ValueAnimation_1.Recycle.html"
source_sha256: 09e7b0afed6293acc0e6afcc7d080c21d32dce6888e465d70d9cc5546751cac1
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ValueAnimation<T0>](UIElements.Experimental.ValueAnimation_1.md).Recycle

## Declaration

```csharp
public void Recycle();
```

### Description

Returns this animation object into its object pool.

Keeping a reference to the animation object afterwards could lead to unspecified behaviour.
