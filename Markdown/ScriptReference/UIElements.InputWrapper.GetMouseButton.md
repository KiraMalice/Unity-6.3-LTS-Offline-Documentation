---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.InputWrapper.GetMouseButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.InputWrapper.GetMouseButton.html"
source_sha256: a841954ed369be874715afb13e36cf1a981363b97d34077bcba5f5c41dbb23be
---

**Method group is Obsolete**

# [InputWrapper](UIElements.InputWrapper.md).GetMouseButton

## Declaration

```csharp
Obsolete 


public bool GetMouseButton(int button);
```

### Parameters

| Parameter | Description |
| --- | --- |
| button | The button id. Values are 0 for left button, 1 for right button, 2 for the middle button. |

### Returns

**bool**
Returns whether the given mouse button is held down.

### Description

Interface to Input.GetMouseButton. Can be overridden to provide custom input instead of using the Input class.
