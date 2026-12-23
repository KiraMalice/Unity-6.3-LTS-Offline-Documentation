---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.PathEndsPerfectlyMatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.PathEndsPerfectlyMatch.html"
source_sha256: a5e1fcb1f8e95c867b99483001005a39c27883941741831cc9cf25f2338e62be
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).PathEndsPerfectlyMatch

## Declaration

```csharp
public static bool PathEndsPerfectlyMatch(IList<BezierPathSegment> path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The chain of BezierPathSegments |

### Returns

**bool**
True if the two ends of the chain are at the same location, false otherwise

### Description

Checks if the two ends of a BezierPathSegment chain are at the same location.
