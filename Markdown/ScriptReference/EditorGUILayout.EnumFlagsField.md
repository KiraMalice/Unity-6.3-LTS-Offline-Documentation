---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.EnumFlagsField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.EnumFlagsField.html"
source_sha256: 6f0f46859005c1048aef03abcdc1747c3912205bc3c9647cf9124a4bc72520d5
---

# [EditorGUILayout](EditorGUILayout.md).EnumFlagsField

## Declaration

```csharp
public static Enum EnumFlagsField(Enum enumValue,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Enum EnumFlagsField(Enum enumValue,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Enum EnumFlagsField(string label,
Enum enumValue,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Enum EnumFlagsField(string label,
Enum enumValue,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Enum EnumFlagsField(GUIContent label,
Enum enumValue,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Enum EnumFlagsField(GUIContent label,
Enum enumValue,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Enum EnumFlagsField(GUIContent label,
Enum enumValue,
bool includeObsolete,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Enum EnumFlagsField(GUIContent label,
Enum enumValue,
bool includeObsolete,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label to display in front of the enum flags field. |
| enumValue | Enum flags value. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |
| includeObsolete | Set to true to include Enum values with ObsoleteAttribute. Set to false to exclude Enum values with ObsoleteAttribute. |

### Returns

**Enum**
The enum flags value modified by the user. This is a selection BitMask where each bit represents an Enum value index. (Note this returned value is not itself an Enum).

### Description

Displays a menu with an option for every value of the enum type when clicked.

An option for the value `0` with name "Nothing" and an option for the value `~0` (that is, all bits set) with the name "Everything" are always displayed at the top of the menu. The names for the values `0` and `~0` can be overriden by defining these values in the enum type.  
  
**Note:** This method only supports enums whose underlying types are supported by Unity's serialization system (sbyte, short, int, byte, ushort, or uint). For enums backed by an unsigned type, the "Everything" option should have the value corresponding to all bits set (i.e. `~0` in an unchecked context or the `MaxValue` constant for the type).  
  
![](../../StaticFiles/ScriptRefImages/EditorGUIEnumFlagsField.png)  
*Simple editor window that shows the enum flags field.*

```csharp
using UnityEditor;
using UnityEngine;

class EnumFlagsFieldExample : EditorWindow
{
    enum ExampleFlagsEnum
    {
        None = 0, // Custom name for "Nothing" option
        A = 1 << 0,
        B = 1 << 1,
        AB = A | B, // Combination of two flags
        C = 1 << 2,
        All = ~0, // Custom name for "Everything" option
    }

    ExampleFlagsEnum m_Flags;

    [MenuItem("Examples/EnumFlagsField Example")]
    static void OpenWindow()
    {
        GetWindow<EnumFlagsFieldExample>().Show();
    }

    void OnGUI()
    {
        m_Flags = (ExampleFlagsEnum)EditorGUILayout.EnumFlagsField(m_Flags);
    }
}
```
