---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color32.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color32.html"
source_sha256: 37a63cf5edac01375a05d97dd47a6ec1052f01d6de4c8f86386bb6e62c384838
---

# Color32

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Representation of RGBA colors in 32 bit format.

Each color component is a byte value with a range from 0 to 255.  
  
Components ([r](Color32-r.md),[g](Color32-g.md),[b](Color32-b.md)) define a color in RGB color space. Alpha component ([a](Color32-a.md))
defines transparency - alpha of 255 is completely opaque, alpha of zero is completely
transparent.

### Properties

| Property | Description |
| --- | --- |
| [a](Color32-a.md) | Alpha component of the color. |
| [b](Color32-b.md) | Blue component of the color. |
| [g](Color32-g.md) | Green component of the color. |
| [r](Color32-r.md) | Red component of the color. |
| [this[int]](Color32.Index_operator.md) | Access the red (r), green (g), blue (b), and alpha (a) color components using [0], [1], [2], [3] respectively. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Color32](Color32-ctor.md) | Constructs a new Color32 with given r, g, b, a components. |

### Public Methods

| Method | Description |
| --- | --- |
| [ToString](Color32.ToString.md) | Returns a formatted string for this color. |

### Static Methods

| Method | Description |
| --- | --- |
| [Lerp](Color32.Lerp.md) | Linearly interpolates between colors a and b using the interpolation ratio t. |
| [LerpUnclamped](Color32.LerpUnclamped.md) | Linearly interpolates between colors a and b using the interpolation ratio t. |

### Operators

| Operator | Description |
| --- | --- |
| [Color](Color32-operator_Color32.md) | Color32 can be implicitly converted to and from Color. |
| [Color32](Color32-operator_Color.md) | Color32 can be implicitly converted to and from Color. |
