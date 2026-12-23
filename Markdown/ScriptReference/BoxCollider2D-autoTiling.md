---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoxCollider2D-autoTiling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoxCollider2D-autoTiling.html"
source_sha256: 742502490aa7995ee9f09ec0187b509844db0b23a61bb0ed783bbe8ef5428cad
---

# [BoxCollider2D](BoxCollider2D.md).autoTiling

## Declaration

```csharp
public bool autoTiling;
```

### Description

Determines whether the BoxCollider2D's shape is automatically updated based on a SpriteRenderer's tiling properties.

When this is true, the Collider's shape is generated from a SpriteRenderer, if one exists as a component of the parent GameObject. The shape generated is dependent on the [SpriteRenderer.drawMode](SpriteRenderer-drawMode.md). Regeneration happens when the `autoTiling` property is set to true, and subsequently every time a change is detected in the associated SpriteRenderer.
