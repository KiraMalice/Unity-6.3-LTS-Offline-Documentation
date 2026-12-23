---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.InputWrapper.GetMouseButtonDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.InputWrapper.GetMouseButtonDown.html"
source_sha256: 49008f7c1b9e8b64caa6c19225f16e034de8946bbb6645f6adbef5f519d0f8a8
---

**Method group is Obsolete**

# [InputWrapper](UIElements.InputWrapper.md).GetMouseButtonDown

## Declaration

```csharp
Obsolete 


public bool GetMouseButtonDown(int button);
```

### Parameters

| Parameter | Description |
| --- | --- |
| button | The button id. Values are 0 for left button, 1 for right button, 2 for the middle button. |

### Returns

**bool**
Returns true during the frame the user pressed the given mouse button.

### Description

Interface to Input.GetMouseButtonDown. Can be overridden to provide custom input instead of using the Input class.
