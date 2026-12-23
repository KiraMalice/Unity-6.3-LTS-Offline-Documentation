---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.PrefixLabel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.PrefixLabel.html"
source_sha256: 22bd75fa41abfb8778fda69d94f6fd511aab0cd061175c84c7fa7815a0f370fc
---

# [EditorGUILayout](EditorGUILayout.md).PrefixLabel

## Declaration

```csharp
public static void PrefixLabel(string label,
GUIStyle followingStyle = "Button");
```

## Declaration

```csharp
public static void PrefixLabel(string label,
GUIStyle followingStyle,
GUIStyle labelStyle);
```

## Declaration

```csharp
public static void PrefixLabel(GUIContent label,
GUIStyle followingStyle = "Button");
```

## Declaration

```csharp
public static void PrefixLabel(GUIContent label,
GUIStyle followingStyle,
GUIStyle labelStyle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Label to show to the left of the control. |

### Description

Make a label in front of some control.

![](../../StaticFiles/ScriptRefImages/SimplePrefixLabelUsage.png)
  
*Simple window that shows the prefix label.*  
  
Note that most editor controls already have built-in optional labels that can be specified as one of the parameters. PrefixLabel can be used when there is no such built-in label available, or when you're creating your own editor control from scratch.  
  
[PrefixLabel](EditorGUILayout.PrefixLabel.md) also ensures that when the label is clicked, the linked control will get keyboard focus (if the control supports keyboard focus). The label is automatically linked to the following control coming after it.

```csharp
using UnityEditor;
using UnityEngine;

public class ExampleClass : EditorWindow
{
    static int ammo = 0;

    [MenuItem("Examples/Prefix Label Usage")]
    static void Init()
    {
        ExampleClass window = (ExampleClass)GetWindow(typeof(ExampleClass));
        window.Show();
    }

    public void OnGUI()
    {
        EditorGUILayout.BeginHorizontal();
        EditorGUILayout.PrefixLabel("Ammo");
        ammo = EditorGUILayout.IntField(ammo);
        EditorGUILayout.EndHorizontal();
    }
}
```
