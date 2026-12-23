---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.GetObjectReferenceValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.GetObjectReferenceValue.html"
source_sha256: c5fad975d5be75c2da76f6560383544fd3f881516bc04a48cf0ebbb89f9f327d
---

# [AnimationUtility](AnimationUtility.md).GetObjectReferenceValue

## Declaration

```csharp
public static bool GetObjectReferenceValue(GameObject root,
EditorCurveBinding binding,
out Object data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | The root GameObject of the animated hierarchy. |
| binding | The binding that defines the path and the properties of the value. |
| data | The resulting object value, if a value exists. |

### Returns

**bool**
Returns True if the value exists. False otherwise.

### Description

Retrieves the object value that the binding points to.

Use this method when recording keyframes.
