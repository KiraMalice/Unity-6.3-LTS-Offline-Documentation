---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PolygonCollider2D.CreatePrimitive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PolygonCollider2D.CreatePrimitive.html"
source_sha256: 8660fad8852bb0afd12df9c527ad59061e70fc440ff38be752c80a2bfcc3d223
---

# [PolygonCollider2D](PolygonCollider2D.md).CreatePrimitive

## Declaration

```csharp
public void CreatePrimitive(int sides,
Vector2 scale = Vector2.one,
Vector2 offset = Vector2.zero);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sides | The number of sides in the polygon. This must be greater than two. |
| scale | The X/Y scale of the polygon. These must be greater than zero. |
| offset | The X/Y offset of the polygon. |

### Description

Creates as regular primitive polygon with the specified number of sides.
