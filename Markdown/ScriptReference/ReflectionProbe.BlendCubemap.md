---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe.BlendCubemap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe.BlendCubemap.html"
source_sha256: d8c0011740601ce04acad60a47304cac713fe2b50a09d81861bcf8bace370042
---

# [ReflectionProbe](ReflectionProbe.md).BlendCubemap

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp
public static bool BlendCubemap(Texture src,
Texture dst,
float blend,
RenderTexture target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | Cubemap to blend from. |
| dst | Cubemap to blend to. |
| blend | Blend weight. |
| target | RenderTexture which will hold the result of the blend. |

### Returns

**bool**
Returns trues if cubemaps were blended, false otherwise.

### Description

Utility method to blend 2 cubemaps into a target render texture.
