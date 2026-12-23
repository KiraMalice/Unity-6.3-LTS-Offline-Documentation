---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.GraphView.UnserializeAndPasteDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.GraphView.UnserializeAndPasteDelegate.html"
source_sha256: cd0638bc21d1f9bb7792d454c20e9ebe9fdb34b6127adfae7a83d6701daf5ebf
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphView](Experimental.GraphView.GraphView.md).UnserializeAndPasteDelegate

## Declaration

```csharp
public delegate void UnserializeAndPasteDelegate(string operationName,
string data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| operationName | Name of operation for undo/redo labels. |
| data | Serialized data. |

### Description

Delegate for unserializing and pasting elements.
