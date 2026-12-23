---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsChain.SetOwner.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsChain.SetOwner.html"
source_sha256: 6ce7f10fd725fcae221462ea90a61dce164820862867d76b56489eebd3c7273c
---

# [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md).SetOwner

## Declaration

```csharp
public int SetOwner(Object owner);
```

### Parameters

| Parameter | Description |
| --- | --- |
| owner | The object that owns this chain. This can be NULL if not required. |

### Returns

**int**
An owner key that must be passed to [PhysicsChain.Destroy](LowLevelPhysics2D.PhysicsChain.Destroy.md) when destroying the chain.

### Description

Set the (optional) owner object associated with this chain and return an owner key that must be specified when destroying the shape with [PhysicsChain.Destroy](LowLevelPhysics2D.PhysicsChain.Destroy.md).
The physics system provides access to all objects, including the ability to destroy them so this feature can be used to stop accidental destruction of objects that are owned by other objects.
You can only set the owner once, multiple attempts will produce a warning.
It is also valid to not specify an owner object (NULL) to simply gain an owner key however it can be useful, if simply for debugging purposes and discovery, to know which object is the owner.
