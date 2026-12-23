---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.LogarithmicIntSlider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.LogarithmicIntSlider.html"
source_sha256: a818245ab006fcf1ce6c235d2de369f624cde386094c9f410f846e50923864c7
---

# [EditorGUI](EditorGUI.md).LogarithmicIntSlider

## Declaration

```csharp
public static int LogarithmicIntSlider(Rect position,
string label,
int sliderValue,
int leftValue,
int rightValue,
int logbase,
int textFieldMin,
int textFieldMax);
```

## Declaration

```csharp
public static int LogarithmicIntSlider(Rect position,
GUIContent label,
int sliderValue,
int leftValue,
int rightValue,
int logbase,
int textFieldMin,
int textFieldMax);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the long field. |
| label | Label to display in front of the long field. |
| sliderValue | The value to edit. |
| leftValue | The value at the left end of the slider. |
| rightValue | The value at the right end of the slider. |
| logbase | The logarithm base. The resulting value will be a power of this value. |
| textFieldMin | The value to display at the left end of the slider. |
| textFieldMax | The value to display at the right end of the slider. |

### Returns

**int**
The value entered by the user.

### Description

Makes a text field for entering an integer on a logarithmic scale.

Additional resources: [IntField](EditorGUI.IntField.md), [FloatField](EditorGUI.FloatField.md), [DoubleField](EditorGUI.DoubleField.md).
