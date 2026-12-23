---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BindingExtensions.BindProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BindingExtensions.BindProperty.html"
source_sha256: b9e23e9f882b9f9664264a9bcf66e06300506207e568a22d72a894120c26f3d0
---

# [BindingExtensions](UIElements.BindingExtensions.md).BindProperty

## Declaration

```csharp
public static SerializedProperty BindProperty(UIElements.IBindable field,
SerializedObject obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| field | VisualElement field editing a property. |
| obj | Root SerializedObject containing the bindable property. |

### Returns

**SerializedProperty**
The serialized object that owns the bound property.

### Description

Binds a property to a field and synchronizes their values. This method finds the property using the field's binding path.

---

## Declaration

```csharp
public static void BindProperty(UIElements.IBindable field,
SerializedProperty property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| field | VisualElement field editing a property. |
| property | The SerializedProperty to bind. |

### Description

Binds a property to a field and synchronizes their values.
