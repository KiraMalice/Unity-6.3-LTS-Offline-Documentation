---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PropertyDrawer.CreatePropertyGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PropertyDrawer.CreatePropertyGUI.html"
source_sha256: 812f10288beb945230230b8af95ee12e20e77328ae922d91f44fc3e874fbd32e
---

# [PropertyDrawer](PropertyDrawer.md).CreatePropertyGUI

## Declaration

```csharp
public UIElements.VisualElement CreatePropertyGUI(SerializedProperty property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The SerializedProperty to make the custom GUI for. |

### Returns

**VisualElement**
The element containing the custom GUI.

### Description

Creates custom GUI with UI Toolkit for the property.

See [PropertyDrawer](PropertyDrawer.md) for an example of making a custom property drawer that uses CreatePropertyGUI.
