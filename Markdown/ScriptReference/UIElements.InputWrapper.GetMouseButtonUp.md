---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.InputWrapper.GetMouseButtonUp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.InputWrapper.GetMouseButtonUp.html"
source_sha256: 80d4ce0f28be68dbc6670bd8cbb0a4ce9f4b8a39622a6f7e38184da890cb454d
---

**Method group is Obsolete**

# [InputWrapper](UIElements.InputWrapper.md).GetMouseButtonUp

## Declaration

```csharp
Obsolete 


public bool GetMouseButtonUp(int button);
```

### Parameters

| Parameter | Description |
| --- | --- |
| button | The button id. Values are 0 for left button, 1 for right button, 2 for the middle button. |

### Returns

**bool**
Returns true during the frame the user releases the given mouse button.

### Description

Interface to Input.GetMouseButtonUp. Can be overridden to provide custom input instead of using the Input class.
