---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.SVGParser.ImportSVG.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.SVGParser.ImportSVG.html"
source_sha256: 7275e2e258d1f66c0c8cd926a42a295275357d3ea541f49834493420e5273c42
---

# [SVGParser](Unity.VectorGraphics.SVGParser.md).ImportSVG

## Declaration

```csharp
public static Unity.VectorGraphics.SVGParser.SceneInfo ImportSVG(TextReader textReader,
float dpi,
float pixelsPerUnit,
int windowWidth,
int windowHeight,
bool clipViewport);
```

### Parameters

| Parameter | Description |
| --- | --- |
| textReader | The reader object containing the SVG file data |
| dpi | The DPI of the SVG file, or 0 to use the device's DPI |
| pixelsPerUnit | How many SVG units fit in a Unity unit |
| windowWidth | The default with of the viewport, may be 0 |
| windowHeight | The default height of the viewport, may be 0 |
| clipViewport | Whether the vector scene should be clipped by the SVG document's viewport |

### Returns

**SceneInfo**
A SceneInfo object containing the scene data

### Description

Kicks off an SVG file import.

---

## Declaration

```csharp
public static Unity.VectorGraphics.SVGParser.SceneInfo ImportSVG(TextReader textReader,
Unity.VectorGraphics.ViewportOptions viewportOptions,
float dpi,
float pixelsPerUnit,
int windowWidth,
int windowHeight);
```

### Parameters

| Parameter | Description |
| --- | --- |
| textReader | The reader object containing the SVG file data |
| viewportOptions | The viewport options to use |
| dpi | The DPI of the SVG file, or 0 to use the device's DPI |
| pixelsPerUnit | How many SVG units fit in a Unity unit |
| windowWidth | The default with of the viewport, may be 0 |
| windowHeight | The default height of the viewport, may be 0 |

### Returns

**SceneInfo**
A SceneInfo object containing the scene data

### Description

Kicks off an SVG file import.
