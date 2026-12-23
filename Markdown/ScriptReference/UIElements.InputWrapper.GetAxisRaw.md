---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.InputWrapper.GetAxisRaw.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.InputWrapper.GetAxisRaw.html"
source_sha256: db680e2ec7eb09013792367c5ce95fb2f5fd2a2acaa6f34bffed4df380f9f013
---

**Method group is Obsolete**

# [InputWrapper](UIElements.InputWrapper.md).GetAxisRaw

## Declaration

```csharp
Obsolete 


public float GetAxisRaw(string axisName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| axisName | Axis name to check |

### Returns

**float**
Returns the value of the virtual axis identified by axisName with no smoothing filtering applied.

### Description

Interface to Input.GetAxisRaw. Can be overridden to provide custom input instead of using the Input class.
