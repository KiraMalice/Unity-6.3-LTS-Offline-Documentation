---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.BezierPathSegment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.BezierPathSegment.html"
source_sha256: 9d63a3f92d44ebadd2ad4e4b60e5cfb5d3d84685fa9dd41ed7e32c80d2a6d9c0
---

# BezierPathSegment

struct in
Unity.VectorGraphics

## Declaration

```csharp

```

### Description

A bezier path segment.

Like [BezierSegment](Unity.VectorGraphics.BezierSegment.md) but implies connectivity of segments, where `segments[0].P3` is actually `segments[1].P0`.

### Properties

| Property | Description |
| --- | --- |
| [P0](Unity.VectorGraphics.BezierPathSegment.P0.md) | Origin point of the segment. |
| [P1](Unity.VectorGraphics.BezierPathSegment.P1.md) | First control point of the segment. |
| [P2](Unity.VectorGraphics.BezierPathSegment.P2.md) | Second control point of the segment. |
