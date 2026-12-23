---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.DelayedIntField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.DelayedIntField.html"
source_sha256: 02f099596885243ab01ccfeb66d3ee39f3a19e6b05294e66477785141303bc30
---

# [EditorGUI](EditorGUI.md).DelayedIntField

## Declaration

```csharp
public static int DelayedIntField(Rect position,
int value,
GUIStyle style = EditorStyles.numberField);
```

## Declaration

```csharp
public static int DelayedIntField(Rect position,
string label,
int value,
GUIStyle style = EditorStyles.numberField);
```

## Declaration

```csharp
public static int DelayedIntField(Rect position,
GUIContent label,
int value,
GUIStyle style = EditorStyles.numberField);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the int field. |
| label | Optional label to display in front of the int field. |
| value | The value to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |

### Returns

**int**
The value entered by the user. Note that the return value will not change until the user has pressed enter or focus is moved away from the int field.

### Description

Makes a delayed text field for entering integers.

Similar to [EditorGUI.IntField](EditorGUI.IntField.md) but will not return the new value until the user has pressed enter or focus is moved away from the int field.

---

## Declaration

```csharp
public static void DelayedIntField(Rect position,
SerializedProperty property,
GUIContent label = null);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the int field. |
| property | The int property to edit. |
| label | Optional label to display in front of the int field. Pass [GUIContent.none](GUIContent-none.md) to hide label. |

### Description

The value entered by the user. Note that the return value will not change until the user has pressed enter or focus is moved away from the int field.

Similar to [EditorGUI.IntField](EditorGUI.IntField.md) but will not return the new value until the user has pressed enter or focus is moved away from the int field.
