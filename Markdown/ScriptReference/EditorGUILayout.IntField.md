---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.IntField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.IntField.html"
source_sha256: cd61996ea3a592351bfc45cd134a4009e6f88e940c4ad2b9c0abf2c1460c13fa
---

# [EditorGUILayout](EditorGUILayout.md).IntField

## Declaration

```csharp
public static int IntField(int value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int IntField(int value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int IntField(string label,
int value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int IntField(string label,
int value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int IntField(GUIContent label,
int value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int IntField(GUIContent label,
int value,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label to display in front of the int field. |
| value | The value to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**int**
The value entered by the user.

### Description

Make a text field for entering integers.

![](../../StaticFiles/ScriptRefImages/EditorGUILayoutIntField.png)
  
*Clone the Selected object a number of times.*

```csharp
// Editor Script that clones the selected GameObject a number of times.

using UnityEditor;
using UnityEngine;

public class IntFieldExample : EditorWindow
{
    static int clones = 1;

    [MenuItem("Examples/Clone Object")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(IntFieldExample));
        window.Show();
    }

    void OnGUI()
    {
        clones = EditorGUILayout.IntField("Number of clones:", clones);

        if (GUILayout.Button("Clone!"))
        {
            if (!Selection.activeGameObject)
            {
                Debug.Log("Select a GameObject first");
                return;
            }

            for (var i = 0; i < clones; i++)
                Instantiate(Selection.activeGameObject, Vector3.zero, Quaternion.identity);
        }
    }
}
```
