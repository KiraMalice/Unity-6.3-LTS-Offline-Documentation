---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GradientUsageAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GradientUsageAttribute-ctor.html"
source_sha256: da999a264f83f3fcecf9bdd943ecd63f19b5f3ffdadc93ba69a83f56f034200d
---

# GradientUsageAttribute Constructor

## Declaration

```csharp
public GradientUsageAttribute(bool hdr);
```

## Declaration

```csharp
public GradientUsageAttribute(bool hdr,
ColorSpace colorSpace);
```

### Parameters

| Parameter | Description |
| --- | --- |
| hdr | Set to true if the colors should be treated as HDR colors (default value: false). |
| colorSpace | The colors should be treated as from this color space (default value: ColorSpace.Gamma). |

### Description

Attribute for gradient fields. Used to configure the GUI for the Gradient Editor.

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
