---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.ObjectField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.ObjectField.html"
source_sha256: 6f522d4af24ba69766ca2a2f175ef7c9da11dff2f8c900dbd32b1cbe5cbada8a
---

# [EditorGUILayout](EditorGUILayout.md).ObjectField

## Declaration

```csharp
public static Object ObjectField(Object obj,
Type objType,
bool allowSceneObjects,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Object ObjectField(string label,
Object obj,
Type objType,
bool allowSceneObjects,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Object ObjectField(GUIContent label,
Object obj,
Type objType,
bool allowSceneObjects,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Object ObjectField(Object obj,
Type objType,
Object targetBeingEdited,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label in front of the field. |
| obj | The object the field shows. |
| objType | The type of the objects that can be assigned. |
| allowSceneObjects | Allow assigning Scene objects. See Description for more info. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`. Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |
| targetBeingEdited | Optional object used to filter selection criteria. If the target object is persistent, scene objects are available for selection. If the target object is a GameObject or Component, the selection is limited to objects within the same scene as the target. |

### Returns

**Object**
The object that has been set by the user.

### Description

Make a field to receive any object type.

You can assign objects either by drag and drop or by selecting an object using the Object Picker.  
  
Ensure that the **allowSceneObjects** parameter is false if the object reference is stored as part of an asset, since assets can't store references to objects in a Scene.  
  
If the ObjectField is part of a custom Editor for a script component, use EditorUtility.IsPersistent() to check if the component is on an asset or a Scene object.  
  
See the example in the [Editor](Editor.md) class for further information.  
  
![](../../StaticFiles/ScriptRefImages/QuickHelperObjectField.png)  
*Search for a help page by selecting the GameObject in the Object Field.*

```csharp
// EditorScript that quickly searches for a help page
// about the selected Object.
//
// If no such page is found in the Manual it opens the Unity forum.

using UnityEditor;
using UnityEngine;
using System.Collections;

public class ExampleClass : EditorWindow
{
    public Object source;

    [MenuItem("Example/ObjectField Example _h")]
    static void Init()
    {
        var window = GetWindowWithRect<ExampleClass>(new Rect(0, 0, 165, 100));
        window.Show();
    }

    void OnGUI()
    {
        EditorGUILayout.BeginHorizontal();
        source = EditorGUILayout.ObjectField(source, typeof(Object), true);
        EditorGUILayout.EndHorizontal();

        if (GUILayout.Button("Search!"))
        {
            if (source == null)
                ShowNotification(new GUIContent("No object selected for searching"));
            else if (Help.HasHelpForObject(source))
                Help.ShowHelpForObject(source);
            else
                Help.BrowseURL("https://forum.unity3d.com/search.php");
        }
    }
}
```

You can also use the `options` parameter to change the look of the control. The following example changes the look of a Sprite ObjectField that is displayed with a large field format.  
  
![](../../StaticFiles/ScriptRefImages/SpriteObjectField.png)  
*Two different layout options for a sprite field.*

```csharp
using UnityEditor;
using UnityEngine;

public class SpriteExample : EditorWindow
{
    public Sprite sprite;

    [MenuItem("Example/ObjectField Sprite Example")]
    static void Init()
    {
        var window = GetWindowWithRect<SpriteExample>(new Rect(0, 0, 165, 100));
        window.Show();
    }

    void OnGUI()
    {
        sprite = EditorGUILayout.ObjectField(sprite, typeof(Sprite), false, GUILayout.Height(EditorGUIUtility.singleLineHeight)) as Sprite;
    }
}
```

---

## Declaration

```csharp
public static void ObjectField(SerializedProperty property,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void ObjectField(SerializedProperty property,
GUIContent label,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void ObjectField(SerializedProperty property,
Type objType,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void ObjectField(SerializedProperty property,
Type objType,
GUIContent label,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The object reference property the field shows. |
| objType | The type of the objects that can be assigned. |
| label | Optional label in front of the field. Pass [GUIContent.none](GUIContent-none.md) to hide the label. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Make a field to receive any object type.

Obsoleted. Use the overloads at the top of the page, with the **allowSceneObjects** parameter.
