---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BindingResult-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BindingResult-ctor.html"
source_sha256: 9f2903b04cdb533f9d3915b1feeca343996120e118aa2365e04a4d74a6175119
---

# BindingResult Constructor

## Declaration

```csharp
public BindingResult(UIElements.BindingStatus status,
string message);
```

### Parameters

| Parameter | Description |
| --- | --- |
| status | The status of the binding. |
| message | The message linked to the status. |

### Description

Constructs a binding result.

The message is ignored when status is set to [BindingStatus.Success](UIElements.BindingStatus.Success.md).
