---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.TessellateScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.TessellateScene.html"
source_sha256: 6fbd2e6a44654c54687d5f80ff6a45524ef55841ac4680287b296828527f6d4a
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).TessellateScene

## Declaration

```csharp
public static List<Geometry> TessellateScene(Unity.VectorGraphics.Scene scene,
Unity.VectorGraphics.VectorUtils.TessellationOptions tessellationOptions,
Dictionary<SceneNode,float> nodeOpacities);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The scene containing the hierarchy to tessellate |
| tessellationOptions | The tessellation options |
| nodeOpacities | If provided, the resulting node opacities |

### Returns

**List<Geometry>**
A list of tesselated geometry

### Description

Tessellates a Scene object into triangles.
