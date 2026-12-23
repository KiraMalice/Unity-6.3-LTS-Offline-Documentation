---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyDrawer.OnGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyDrawer.OnGUI.html"
source_sha256: 9157aa34a15fc3c8a5ce608eb708b67d2b1703d2b5672f31ce61b033e896e471
---

# [MaterialPropertyDrawer](MaterialPropertyDrawer.md).OnGUI

## Declaration

```csharp
public void OnGUI(Rect position,
MaterialProperty prop,
string label,
MaterialEditor editor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the property GUI. |
| prop | The [MaterialProperty](MaterialProperty.md) to make the custom GUI for. |
| label | The label of this property. |
| editor | Current material editor. |

### Description

Override this method to make your own GUI for the property.
