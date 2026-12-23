---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle-axes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.PrimitiveBoundsHandle-axes.html"
source_sha256: 45bc27f7cdc47ad91133c21c66680f2bf4b0d404a0dd223f325aae2c6291ad85
---

# [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md).axes

## Declaration

```csharp
public IMGUI.Controls.PrimitiveBoundsHandle.Axes axes;
```

### Description

Flags specifying which axes should display control handles.

By default, all axes are enabled. You can use bitwise operations to enable or disable individual axes. Disabled axes are flattened out.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.IMGUI.Controls;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        // create a 2D box handle that only works on the x- and y-axes
        BoxBoundsHandle box = new BoxBoundsHandle("MyBox".GetHashCode());
        box.axes = PrimitiveBoundsHandle.Axes.X | PrimitiveBoundsHandle.Axes.Y;
    }
}
```
