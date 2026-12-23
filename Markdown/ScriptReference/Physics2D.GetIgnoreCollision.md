---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.GetIgnoreCollision.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.GetIgnoreCollision.html"
source_sha256: d91fe19dd00d26eea5dd92fcac7053713650462955d22caebe90b9eef31cdc58
---

# [Physics2D](Physics2D.md).GetIgnoreCollision

## Declaration

```csharp
public static bool GetIgnoreCollision(Collider2D collider1,
Collider2D collider2);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider1 | The first Collider to compare to `collider2`. |
| collider2 | The second Collider to compare to `collider1`. |

### Returns

**bool**
Whether the collision detection system will ignore all collisions/triggers between `collider1` and `collider2` or not.

### Description

Checks whether the collision detection system will ignore all collisions/triggers between `collider1` and `collider2` or not.
