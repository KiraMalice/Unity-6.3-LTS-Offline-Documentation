---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PolygonCollider2D-autoTiling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PolygonCollider2D-autoTiling.html"
source_sha256: 880c5f3884b331e94cf8e665987ba465ded0a3073be837e06a30ebd1daff43ab
---

# [PolygonCollider2D](PolygonCollider2D.md).autoTiling

## Declaration

```csharp
public bool autoTiling;
```

### Description

Determines whether the PolygonCollider2D's shape is automatically updated based on a SpriteRenderer's tiling properties.

When this is true, the Collider's shape is generated from a SpriteRenderer, if one exists as a component of the parent GameObject. The shape generated is dependent on the [SpriteRenderer.drawMode](SpriteRenderer-drawMode.md). Regeneration happens when the `autoTiling` property is set to true, and subsequently every time a change is detected in the associated SpriteRenderer.
