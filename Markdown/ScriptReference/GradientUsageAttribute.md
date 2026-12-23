---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GradientUsageAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GradientUsageAttribute.html"
source_sha256: 5358349b38f1faf3aab33a8f9bea21c73ec649a48223c72c133a17412656eeba
---

# GradientUsageAttribute

class in
UnityEngine

/

Inherits from:[PropertyAttribute](PropertyAttribute.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Controls how the [Gradient](Gradient.md) inspector editor treats the color values.

Use this attribute on a Gradient public script variable. You can control the [colorSpace](GradientUsageAttribute-colorSpace.md) and [hdr](GradientUsageAttribute-hdr.md) flags.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // Inspector editor for this gradient
    // allows to setup regular low dynamic range
    // colors.
    public Gradient defaultGradient;

    // Inspector editor for this gradient allows
    // to setup HDR colors.
    [GradientUsage(true)]
    public Gradient hdrGradient;
}
```

### Properties

| Property | Description |
| --- | --- |
| [colorSpace](GradientUsageAttribute-colorSpace.md) | The color space the Gradient uses. |
| [hdr](GradientUsageAttribute-hdr.md) | If set to true the Gradient uses HDR colors. |

### Constructors

| Constructor | Description |
| --- | --- |
| [GradientUsageAttribute](GradientUsageAttribute-ctor.md) | Attribute for gradient fields. Used to configure the GUI for the Gradient Editor. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
