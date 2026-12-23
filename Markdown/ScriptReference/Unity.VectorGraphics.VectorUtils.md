---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.html"
source_sha256: ef5be398d67781486827cb9f691018730c95b5c7adf4565896c3d81ca81db79b
---

# VectorUtils

class in
Unity.VectorGraphics

## Declaration

```csharp

```

### Description

Provides various tools to work with vector graphics.

### Static Properties

| Property | Description |
| --- | --- |
| [Epsilon](Unity.VectorGraphics.VectorUtils.Epsilon.md) | A small value used everywhere by the vector graphics package. |

### Static Methods

| Method | Description |
| --- | --- |
| [ApproximateSceneNodeBounds](Unity.VectorGraphics.VectorUtils.ApproximateSceneNodeBounds.md) | Computes a rough approximation of the node hierarchy bounds. |
| [BezierSegmentsToPath](Unity.VectorGraphics.VectorUtils.BezierSegmentsToPath.md) | Converts an array of BezierSegments into a connected path. |
| [BezierSegmentToPath](Unity.VectorGraphics.VectorUtils.BezierSegmentToPath.md) | Convert a segments into a path. |
| [Bounds](Unity.VectorGraphics.VectorUtils.Bounds.md) | Computes the bounds of a bezier path. |
| [BuildRectangleContour](Unity.VectorGraphics.VectorUtils.BuildRectangleContour.md) | Builds a BezierContour from a Rectangle. |
| [BuildSprite](Unity.VectorGraphics.VectorUtils.BuildSprite.md) | Builds a sprite asset from a scene tessellation. |
| [BuildVectorImage](Unity.VectorGraphics.VectorUtils.BuildVectorImage.md) | Builds a sprite asset from a scene tessellation. |
| [Eval](Unity.VectorGraphics.VectorUtils.Eval.md) | Evaluates the position on a curve segment. |
| [EvalFull](Unity.VectorGraphics.VectorUtils.EvalFull.md) | Evalutes both the position and tangent on a curve segment. |
| [EvalNormal](Unity.VectorGraphics.VectorUtils.EvalNormal.md) | Evalutes the normal on a curve segment. |
| [EvalTangent](Unity.VectorGraphics.VectorUtils.EvalTangent.md) | Evaluates the tangent on a curve segment. |
| [FillMesh](Unity.VectorGraphics.VectorUtils.FillMesh.md) | Fills a mesh geometry from a scene tessellation. |
| [FillUVs](Unity.VectorGraphics.VectorUtils.FillUVs.md) | Fill the UVs of the geometry using the provided texture atlas. |
| [FindBezierLineIntersections](Unity.VectorGraphics.VectorUtils.FindBezierLineIntersections.md) | Find the intersections (up to three) between a line and a curve segment. |
| [FlipSegment](Unity.VectorGraphics.VectorUtils.FlipSegment.md) | Flips a segment direction. |
| [FlipVerticesInBounds](Unity.VectorGraphics.VectorUtils.FlipVerticesInBounds.md) | Flip the vertices (in-place) inside their axis-aligned bounding-box. |
| [GenerateAtlas](Unity.VectorGraphics.VectorUtils.GenerateAtlas.md) | Generates a Texture2D atlas containing the textures and gradients for the vector geometry. |
| [GenerateAtlasAndFillUVs](Unity.VectorGraphics.VectorUtils.GenerateAtlasAndFillUVs.md) | Generates a Texture2D atlas containing the textures and gradients for the vector geometry, and fill the UVs of the geometry. |
| [IntersectLines](Unity.VectorGraphics.VectorUtils.IntersectLines.md) | Finds the intersection between two infinite lines |
| [IntersectLineSegments](Unity.VectorGraphics.VectorUtils.IntersectLineSegments.md) | Finds the intersection between two line segments |
| [MakeArc](Unity.VectorGraphics.VectorUtils.MakeArc.md) | Approximates a circle arc with up to 4 segments. |
| [MakeCircleShape](Unity.VectorGraphics.VectorUtils.MakeCircleShape.md) | Builds a circle shape. |
| [MakeEllipseShape](Unity.VectorGraphics.VectorUtils.MakeEllipseShape.md) | Builds an ellipse shape. |
| [MakeLine](Unity.VectorGraphics.VectorUtils.MakeLine.md) | Builds a line segment. |
| [MakePathLine](Unity.VectorGraphics.VectorUtils.MakePathLine.md) | Builds a line path segment. |
| [MakeRectangleShape](Unity.VectorGraphics.VectorUtils.MakeRectangleShape.md) | Builds a rectangle shape. |
| [PathEndsPerfectlyMatch](Unity.VectorGraphics.VectorUtils.PathEndsPerfectlyMatch.md) | Checks if the two ends of a BezierPathSegment chain are at the same location. |
| [PathSegmentAtIndex](Unity.VectorGraphics.VectorUtils.PathSegmentAtIndex.md) | Computes the BezierSegment at a given index from a list of BezierPathSegments. |
| [QuadraticToCubic](Unity.VectorGraphics.VectorUtils.QuadraticToCubic.md) | Converts a quadratic bezier to a cubic bezier |
| [RealignVerticesInBounds](Unity.VectorGraphics.VectorUtils.RealignVerticesInBounds.md) | Realigns the vertices (in-place) inside their axis-aligned bounding-box. |
| [RenderSprite](Unity.VectorGraphics.VectorUtils.RenderSprite.md) | Draws a vector sprite using the provided material. |
| [RenderSpriteToTexture2D](Unity.VectorGraphics.VectorUtils.RenderSpriteToTexture2D.md) | Renders a vector sprite to Texture2D. |
| [SceneNodeBounds](Unity.VectorGraphics.VectorUtils.SceneNodeBounds.md) | Computes a pretty accurate approximation of the scene bounds. |
| [SceneNodes](Unity.VectorGraphics.VectorUtils.SceneNodes.md) | Lists every nodes under a root node. |
| [SegmentLength](Unity.VectorGraphics.VectorUtils.SegmentLength.md) | Computes the length of a single curve segment. |
| [SegmentsInPath](Unity.VectorGraphics.VectorUtils.SegmentsInPath.md) | Iterates through every segment in a list of path segments. |
| [SegmentsLength](Unity.VectorGraphics.VectorUtils.SegmentsLength.md) | Computes the combined length of a segment chain. |
| [SegmentsLengths](Unity.VectorGraphics.VectorUtils.SegmentsLengths.md) | Computes the individual lengths of a segment chain. |
| [SplitSegment](Unity.VectorGraphics.VectorUtils.SplitSegment.md) | Splits a curve segment at a given parametric location. |
| [TessellatePath](Unity.VectorGraphics.VectorUtils.TessellatePath.md) | Tessellates a path. |
| [TessellateRect](Unity.VectorGraphics.VectorUtils.TessellateRect.md) | Tessellates a rectangle. |
| [TessellateRectBorder](Unity.VectorGraphics.VectorUtils.TessellateRectBorder.md) | Tessellates a rectangle border. |
| [TessellateScene](Unity.VectorGraphics.VectorUtils.TessellateScene.md) | Tessellates a Scene object into triangles. |
| [TransformBezierPath](Unity.VectorGraphics.VectorUtils.TransformBezierPath.md) | Transforms a path by a transformation matrix. |
| [TransformSegment](Unity.VectorGraphics.VectorUtils.TransformSegment.md) | Transforms a curve segment by a translation, rotation and scaling. |
| [WorldTransformedSceneNodes](Unity.VectorGraphics.VectorUtils.WorldTransformedSceneNodes.md) | Iterates through every nodes under a root with computed transform and opacities. |
