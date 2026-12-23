---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.InspectorElement.FillDefaultInspector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.InspectorElement.FillDefaultInspector.html"
source_sha256: f7a35f92a78fb599e447d754456a24ee7d2ac3218f92bcf877e96ccaed98f780
---

# [InspectorElement](UIElements.InspectorElement.md).FillDefaultInspector

## Declaration

```csharp
public static void FillDefaultInspector(UIElements.VisualElement container,
SerializedObject serializedObject,
Editor editor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The parent VisualElement |
| serializedObject | The SerializedObject to inspect |
| editor | The editor currently used |

### Description

Adds default inspector property fields under a container VisualElement.

The following example shows how to fill a container with default inspector fields.
For a complete example, refer to [Create a default Inspector](../Manual/ui-systems/create-default-inspector.md).

```csharp
using UnityEditor;
using UnityEditor.UIElements;
using UnityEngine;
using UnityEngine.UIElements;

[CreateAssetMenu]
public class MyEditorData : ScriptableObject
{
    public string myString;
    public float myFloat;
    public string myInt;
}

[CustomEditor(typeof(MyEditorData))]
public class MyEditor : UnityEditor.Editor
{
    public override VisualElement CreateInspectorGUI()
    {
        var root = new VisualElement();
        root.Add(new Label("My Custom Inspector"));
        InspectorElement.FillDefaultInspector(root, serializedObject, this);
        return root;
    }
}
```

---

## Declaration

```csharp
public static void FillDefaultInspector(UIElements.VisualElement container,
SerializedObject serializedObject,
Editor editor,
params string[] propertiesToExclude);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The parent VisualElement. |
| serializedObject | The SerializedObject to inspect. |
| editor | The Editor currently used. |
| propertiesToExclude | Properties to exclude when populating the Inspector. Properties with name matching [SerializedProperty.name](SerializedProperty-name.md) are skipped. |

### Description

Adds default inspector property fields under a container VisualElement.

The following example shows how to fill a container with default Inspector fields.
For a complete example, refer to [Create a default Inspector](../Manual/ui-systems/create-default-inspector.md).

```csharp
using UnityEditor;
using UnityEditor.UIElements;
using UnityEngine;
using UnityEngine.UIElements;

[CreateAssetMenu]
public class MyEditorData : ScriptableObject
{
    public string myString;
    public float myFloat;
    public string myInt;
}

[CustomEditor(typeof(MyEditorData))]
public class MyEditor : UnityEditor.Editor
{
    public override VisualElement CreateInspectorGUI()
    {
        var root = new VisualElement();
        root.Add(new Label("My Custom Inspector"));
        InspectorElement.FillDefaultInspector(root, serializedObject, this);
        return root;
    }
}
```

The following example shows how to fill a container with default Inspector fields, excluding a specific property that is displayed as a Slider.

```csharp
using UnityEditor;
using UnityEditor.UIElements;
using UnityEngine;
using UnityEngine.UIElements;

[CreateAssetMenu]
public class MyEditorDataExclude : ScriptableObject
{
    public string myString;
    public float myFloat;
    public string myInt;
}

[CustomEditor(typeof(MyEditorDataExclude))]
public class MyEditorExclude : UnityEditor.Editor
{
    public override VisualElement CreateInspectorGUI()
    {
        var root = new VisualElement();
        root.Add(new Label("My Custom Inspector"));

        var myFloatSlider = new Slider { bindingPath = "myFloat", label = "My Float" };
        root.Add(myFloatSlider);

        // Draw all properties except "myFloat"
        InspectorElement.FillDefaultInspector(root, serializedObject, this, "myFloat");
        return root;
    }
}
```
