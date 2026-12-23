---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.LayerField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.LayerField.html"
source_sha256: 8d64b5417c537155cc3884cdd14c0c060785248022e9834105278e406c3e2684
---

# [EditorGUI](EditorGUI.md).LayerField

## Declaration

```csharp
public static int LayerField(Rect position,
int layer,
GUIStyle style = EditorStyles.popup);
```

## Declaration

```csharp
public static int LayerField(Rect position,
string label,
int layer,
GUIStyle style = EditorStyles.popup);
```

## Declaration

```csharp
public static int LayerField(Rect position,
GUIContent label,
int layer,
GUIStyle style = EditorStyles.popup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the field. |
| label | Optional label in front of the field. |
| layer | The layer shown in the field. |
| style | Optional [GUIStyle](GUIStyle.md). |

### Returns

**int**
The layer selected by the user.

### Description

Makes a layer selection field.

![](../../StaticFiles/ScriptRefImages/EditorGUILayerField.png)
  
*Layer field in an Editor Window.*

```csharp
using UnityEngine;
using UnityEditor;


// Change the Tag and/or the layer of the selected GameObjects.

class EditorGUITagLayerField : EditorWindow
{
    string selectedTag = "";
    int selectedLayer = 0;

    [MenuItem("Examples/Tag - Layer for Selection")]
    static void Init()
    {
        var window = GetWindow<EditorGUITagLayerField>();
        window.position = new Rect(0, 0, 350, 70);
        window.Show();
    }

    void OnGUI()
    {
        selectedTag = EditorGUI.TagField(
            new Rect(3, 3, position.width / 2 - 6, 20),
            "New Tag:",
            selectedTag);

        selectedLayer = EditorGUI.LayerField(
            new Rect(position.width / 2 + 3, 3, position.width / 2 - 6, 20),
            "New Layer:",
            selectedLayer);

        if (Selection.activeGameObject)
        {
            if (GUI.Button(new Rect(3, 25, 90, 17), "Change Tags"))
            {
                foreach (GameObject go in Selection.gameObjects)
                {
                    go.tag = selectedTag;
                }
            }

            if (GUI.Button(new Rect(position.width - 96, 25, 90, 17), "Change Layers"))
            {
                foreach (GameObject go in Selection.gameObjects)
                {
                    go.layer = selectedLayer;
                }
            }
        }
    }

    void OnInspectorUpdate()
    {
        Repaint();
    }
}
```
