---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.PathSegmentAtIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.PathSegmentAtIndex.html"
source_sha256: 668ee74d3233b5c1b1203912a69315d9a5a30959adcaaa1ffb911ec45a197a51
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).PathSegmentAtIndex

## Declaration

```csharp
public static Unity.VectorGraphics.BezierSegment PathSegmentAtIndex(IList<BezierPathSegment> path,
int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The chain of BezierPathSegments |
| index | The segment index |

### Returns

**BezierSegment**
The BezierSegment at the given index

### Description

Computes the BezierSegment at a given index from a list of BezierPathSegments.
