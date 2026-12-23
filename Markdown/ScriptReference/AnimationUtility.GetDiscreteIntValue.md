---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.GetDiscreteIntValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.GetDiscreteIntValue.html"
source_sha256: aabe3df871bad5f055b749fc57143e0c7b0eb4dc5e14b2c609984467aaf17253
---

# [AnimationUtility](AnimationUtility.md).GetDiscreteIntValue

## Declaration

```csharp
public static bool GetDiscreteIntValue(GameObject root,
EditorCurveBinding binding,
out int data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | The root GameObject of the animated hierarchy. |
| binding | The binding that defines the path and the properties of the value. |
| data | The resulting integer value, if a value exists. |

### Returns

**bool**
Returns True if the value exists. False otherwise.

### Description

Retrieves the discrete integer value that the binding points to.

Use this method when recording keyframes.
