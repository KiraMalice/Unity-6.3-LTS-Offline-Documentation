---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.InputWrapper.GetButtonDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.InputWrapper.GetButtonDown.html"
source_sha256: d625ccfe72ea3a1bfb6a04302006170150ad22f415b70609ee953867142d5bbf
---

**Method group is Obsolete**

# [InputWrapper](UIElements.InputWrapper.md).GetButtonDown

## Declaration

```csharp
Obsolete 


public bool GetButtonDown(string buttonName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buttonName | Button name to get |

### Returns

**bool**
Returns true during the frame the user pressed down the virtual button identified by buttonName.

### Description

Interface to Input.GetButtonDown. Can be overridden to provide custom input instead of using the Input class.
