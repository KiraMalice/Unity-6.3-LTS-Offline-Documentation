---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.Toggle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.Toggle.html"
source_sha256: 1f16a55ace6d365b5948d25d111d33976c5c89ec0e2af847c4e6469210c3d6db
---

# [EditorGUILayout](EditorGUILayout.md).Toggle

## Declaration

```csharp
public static bool Toggle(bool value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Toggle(string label,
bool value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Toggle(GUIContent label,
bool value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Toggle(bool value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Toggle(string label,
bool value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool Toggle(GUIContent label,
bool value,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label in front of the toggle. |
| value | The shown state of the toggle. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.   Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**bool**
The selected state of the toggle.

### Description

Make a toggle.

![](../../StaticFiles/ScriptRefImages/EditorGUILayoutToggle.png)
  
*Show a button if the toggle control is selected.*

```csharp
using UnityEngine;
using UnityEditor;

public class EditorGUILayoutToggle : UnityEditor.EditorWindow
{
    bool showBtn = true;

    [MenuItem("Examples/Editor GUILayout Toggle Usage")]
    static void Init()
    {
        EditorGUILayoutToggle window = (EditorGUILayoutToggle)EditorWindow.GetWindow(typeof(EditorGUILayoutToggle), true, "My Empty Window");
        window.Show();
    }

    void OnGUI()
    {
        showBtn = EditorGUILayout.Toggle("Show Button", showBtn);
        if (showBtn)
            if (GUILayout.Button("Close"))
                this.Close();
    }
}
```
