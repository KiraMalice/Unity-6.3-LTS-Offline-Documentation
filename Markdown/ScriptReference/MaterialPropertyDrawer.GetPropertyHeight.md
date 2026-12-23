---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyDrawer.GetPropertyHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyDrawer.GetPropertyHeight.html"
source_sha256: 17075aedab59733ecc970ab41637ea6f551b20d619e09e4bc794e994b275e57d
---

# [MaterialPropertyDrawer](MaterialPropertyDrawer.md).GetPropertyHeight

## Declaration

```csharp
public float GetPropertyHeight(MaterialProperty prop,
string label,
MaterialEditor editor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| prop | The [MaterialProperty](MaterialProperty.md) to make the custom GUI for. |
| label | The label of this property. |
| editor | Current material editor. |

### Description

Override this method to specify how tall the GUI for this property is in pixels.

The default is one line high.
