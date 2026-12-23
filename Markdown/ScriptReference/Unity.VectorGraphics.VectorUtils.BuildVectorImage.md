---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.BuildVectorImage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.BuildVectorImage.html"
source_sha256: 2ab0cfdec2a13596926896ffe23167c218e5f4a149bcb1b7d5814fd6ed892606
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).BuildVectorImage

## Declaration

```csharp
public static UIElements.VectorImage BuildVectorImage(IEnumerable<Geometry> geoms,
uint gradientResolution);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geoms | The list of tessellated Geometry instances |
| gradientResolution | The maximum size of the texture holding gradient data |

### Returns

**VectorImage**
A new VectorImage containing the provided geometry.
The VectorImage may have a texture if the geometry has any texture and/or gradients

### Description

Builds a sprite asset from a scene tessellation.

It is the caller's responsibility to destroy the returned VectorImage using UnityEngine.Object.Destroy.

---

## Declaration

```csharp
public static UIElements.VectorImage BuildVectorImage(Unity.VectorGraphics.SVGParser.SceneInfo sceneInfo);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneInfo | The SVGParser.SceneInfo to build the VectorImage from. |

### Returns

**VectorImage**
A [VectorImage](UIElements.VectorImage.md) constructed from the vector scene definition.

### Description

Builds an antialiased VectorImage from a vector scene definition.

---

## Declaration

```csharp
public static UIElements.VectorImage BuildVectorImage(Unity.VectorGraphics.SVGParser.SceneInfo sceneInfo,
Rect viewport);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneInfo | The SVGParser.SceneInfo to build the VectorImage from. |
| viewport | The viewport rectangle to preserve on the resulting [VectorImage](UIElements.VectorImage.md). The scene contents are positioned relative to the viewport origin, and the resulting VectorImage.size matches the viewport size. Pass [Rect.zero](Rect-zero.md) to compute the viewport from the scene contents. |

### Returns

**VectorImage**
A [VectorImage](UIElements.VectorImage.md) constructed from the vector scene definition.

### Description

Builds an antialiased VectorImage from a vector scene definition, preserving the specified viewport.

The viewport determines the size and offset of the resulting [VectorImage](UIElements.VectorImage.md), but does not clip its content: geometry falling outside the viewport is still included in the vertex data. To clip the scene to the viewport, assign a [SceneNode.Clipper](Unity.VectorGraphics.SceneNode.Clipper.md) to [SVGParser.SceneInfo.Scene](Unity.VectorGraphics.SVGParser.SceneInfo.Scene.md)'s [Scene.Root](Unity.VectorGraphics.Scene.Root.md) before calling this method.
