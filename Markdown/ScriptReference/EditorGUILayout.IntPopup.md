---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.IntPopup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.IntPopup.html"
source_sha256: 88ecbb678b1dd01e45aa7e54ba21863e319dcfe917ac9bf33bfe60c231ee7f2e
---

# [EditorGUILayout](EditorGUILayout.md).IntPopup

## Declaration

```csharp
public static int IntPopup(int selectedValue,
string[] displayedOptions,
int[] optionValues,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int IntPopup(int selectedValue,
string[] displayedOptions,
int[] optionValues,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int IntPopup(int selectedValue,
GUIContent[] displayedOptions,
int[] optionValues,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int IntPopup(int selectedValue,
GUIContent[] displayedOptions,
int[] optionValues,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int IntPopup(string label,
int selectedValue,
string[] displayedOptions,
int[] optionValues,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int IntPopup(string label,
int selectedValue,
string[] displayedOptions,
int[] optionValues,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int IntPopup(GUIContent label,
int selectedValue,
GUIContent[] displayedOptions,
int[] optionValues,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int IntPopup(GUIContent label,
int selectedValue,
GUIContent[] displayedOptions,
int[] optionValues,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label in front of the field. |
| selectedValue | The value of the option the field shows. |
| displayedOptions | An array with the displayed options the user can choose from. |
| optionValues | An array with the values for each option. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**int**
The value of the option that has been selected by the user.

### Description

Make an integer popup selection field.

Takes the currently selected integer as a parameter and returns the integer selected by the user.  
  
![](../../StaticFiles/ScriptRefImages/EditorGUILayoutIntPopup.png)  
*Rescales the current selected GameObject.*

```csharp
// Simple Editor Script that lets you rescale the current selected GameObject.
using UnityEditor;
using UnityEngine;

public class IntPopupExample : EditorWindow
{
    int   selectedSize = 1;
    string[] names = new string[] {"Normal", "Double", "Quadruple"};
    int[] sizes = {1, 2, 4};

    [MenuItem("Examples/Int Popup usage")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(IntPopupExample));
        window.Show();
    }

    void OnGUI()
    {
        selectedSize = EditorGUILayout.IntPopup("Resize Scale: ", selectedSize, names, sizes);
        if (GUILayout.Button("Scale"))
            ReScale();
    }

    void ReScale()
    {
        if (Selection.activeTransform)
            Selection.activeTransform.localScale =
                new Vector3(selectedSize, selectedSize, selectedSize);
        else
            Debug.LogError("No Object selected, please select an object to scale.");
    }
}
```

---

## Declaration

```csharp
Obsolete 


public static void IntPopup(SerializedProperty property,
GUIContent[] displayedOptions,
int[] optionValues,
GUIContent label,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void IntPopup(SerializedProperty property,
GUIContent[] displayedOptions,
int[] optionValues,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void IntPopup(SerializedProperty property,
GUIContent[] displayedOptions,
int[] optionValues,
GUIContent label,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The value of the option the field shows. |
| displayedOptions | An array with the displayed options the user can choose from. |
| optionValues | An array with the values for each option. |
| label | Optional label in front of the field. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Make an integer popup selection field.
