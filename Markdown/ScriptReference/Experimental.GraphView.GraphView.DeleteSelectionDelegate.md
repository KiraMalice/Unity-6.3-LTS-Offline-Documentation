---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.GraphView.DeleteSelectionDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.GraphView.DeleteSelectionDelegate.html"
source_sha256: 9b3988dd5d61c9274907188ea0e03aec667b9f642e1fcc0a4b24bc25473de8dd
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphView](Experimental.GraphView.GraphView.md).DeleteSelectionDelegate

## Declaration

```csharp
public delegate void DeleteSelectionDelegate(string operationName,
Experimental.GraphView.GraphView.AskUser askUser);
```

### Parameters

| Parameter | Description |
| --- | --- |
| operationName | Name of operation for undo/redo labels. |
| askUser | Whether or not to ask the user. |

### Description

Delegate for deleting selection.
