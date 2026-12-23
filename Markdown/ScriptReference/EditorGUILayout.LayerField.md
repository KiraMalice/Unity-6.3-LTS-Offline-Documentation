---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.LayerField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.LayerField.html"
source_sha256: e8e6e05b90d3759a78c9dbdbcc50d269da82ba5783756ddd212cc5a431ef7008
---

# [EditorGUILayout](EditorGUILayout.md).LayerField

## Declaration

```csharp
public static int LayerField(int layer,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int LayerField(int layer,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int LayerField(string label,
int layer,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int LayerField(string label,
int layer,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int LayerField(GUIContent label,
int layer,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int LayerField(GUIContent label,
int layer,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label in front of the field. |
| layer | The layer shown in the field. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**int**
The layer selected by the user.

### Description

Make a layer selection field.

![](../../StaticFiles/ScriptRefImages/EditorGUILayoutLayerField.png)
  
*Set the layer of the selected GameObjects.*

```csharp
// Simple editor script that lets you set the layer for the
// selected GameObjects.

using UnityEngine;
using UnityEditor;

public class LayerFieldExample : EditorWindow
{
    static int selectedLayer = 0;

    [MenuItem("Examples/Layer Field usage")]
    static void Init()
    {
        LayerFieldExample window = (LayerFieldExample)GetWindow(typeof(LayerFieldExample));
        window.Show();
    }

    // Disable menu if we dont have at least 1 gameobject selected
    [MenuItem("Examples/Layer Field usage", true)]
    static bool ValidateSelection()
    {
        return Selection.activeGameObject != null;
    }

    void OnGUI()
    {
        selectedLayer = EditorGUILayout.LayerField("Layer for Objects:", selectedLayer);
        if (GUILayout.Button("Set Layer!"))
            SetLayer();
    }

    static void SetLayer()
    {
        foreach (var go in Selection.gameObjects)
            go.layer = selectedLayer;
    }
}
```
