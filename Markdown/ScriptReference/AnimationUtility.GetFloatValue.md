---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.GetFloatValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.GetFloatValue.html"
source_sha256: 369456d95cbb87b82af3e37ed7f0ef70b43b6212f592b9d3fc7d8780874ab51b
---

# [AnimationUtility](AnimationUtility.md).GetFloatValue

## Declaration

```csharp
public static bool GetFloatValue(GameObject root,
EditorCurveBinding binding,
out float data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | The root GameObject of the animated hierarchy. |
| binding | The binding that defines the path and the properties of the value. |
| data | The resulting float value, if a value exists. |

### Returns

**bool**
Returns True if the value exists. False otherwise.

### Description

Retrieves the float value that the binding points to.

Use this method when recording keyframes.

---

## Declaration

```csharp
Obsolete 


public static bool GetFloatValue(GameObject root,
string relativePath,
Type type,
string propertyName,
out float data);
```

### Description

Samples a curve on the GameObject you pass in and retrieves the current float value.

Use this method when recording keyframes.
