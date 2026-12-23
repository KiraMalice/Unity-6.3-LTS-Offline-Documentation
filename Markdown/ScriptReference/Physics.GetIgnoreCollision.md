---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.GetIgnoreCollision.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.GetIgnoreCollision.html"
source_sha256: a9f1f6840c4a698366abef578a6efc92398885c9598217f25d0f444c79c67258
---

# [Physics](Physics.md).GetIgnoreCollision

## Declaration

```csharp
public static bool GetIgnoreCollision(Collider collider1,
Collider collider2);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider1 | The first collider to compare to `collider2`. |
| collider2 | The second collider to compare to `collider1`. |

### Returns

**bool**
Whether the collision detection system will ignore all collisions/triggers between `collider1` and `collider2` or not.

### Description

Checks whether the collision detection system will ignore all collisions/triggers between `collider1` and `collider2` or not.
