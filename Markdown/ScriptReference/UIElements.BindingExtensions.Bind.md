---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BindingExtensions.Bind.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BindingExtensions.Bind.html"
source_sha256: 9f72cd64fe0dfdd45f34ddb5b37f867c74718c9c02fb43e4d6a01a0c99564d2a
---

# [BindingExtensions](UIElements.BindingExtensions.md).Bind

## Declaration

```csharp
public static void Bind(UIElements.VisualElement element,
SerializedObject obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| element | Root VisualElement containing IBindable fields. |
| obj | Data object. |

### Description

Binds a SerializedObject to fields in the element hierarchy.

Don’t call `Bind()` from the @@Editor.CreateInspectorGUI()@2 or `PropertyDrawer.CreatePropertyGUI()` override. It is called automatically on the hierarchy that these methods return.
