---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomGridBrushAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomGridBrushAttribute-ctor.html"
source_sha256: a3489faf2d68270e0ca55ea7f1fc24a53f532e318cca87b5c20034cefb40feff
---

# CustomGridBrushAttribute Constructor

## Declaration

```csharp
public CustomGridBrushAttribute();
```

## Declaration

```csharp
public CustomGridBrushAttribute(bool hideAssetInstances,
bool hideDefaultInstance,
bool defaultBrush,
string defaultName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| defaultBrush | If set to true, brush will replace Unity built-in brush as the default brush in palette window. |
| defaultName | Name of the default instance of this brush. |
| hideAssetInstanes | Hide all asset instances of this brush in the tile palette window. |
| hideDefaultInstance | Hide the default instance of brush in the tile palette window. |

### Description

Attribute to define the class as a grid brush and to make it available in the palette window.
