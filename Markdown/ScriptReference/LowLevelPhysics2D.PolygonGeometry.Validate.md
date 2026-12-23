---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PolygonGeometry.Validate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PolygonGeometry.Validate.html"
source_sha256: a00d393fcec572b070f49ca0a515216431c1fb328a558bc55eb13d658e83546b
---

# [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md).Validate

## Declaration

```csharp
public LowLevelPhysics2D.PolygonGeometry Validate();
```

### Returns

**PolygonGeometry**
A validated copy of the geometry with updated normals, centroid etc. Depending on the current geometry, the returned geometry may not be valid. See [PolygonGeometry.isValid](LowLevelPhysics2D.PolygonGeometry-isValid.md).

### Description

Get a validated version of the geometry, if possible.
