---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DragAndDrop.HasHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DragAndDrop.HasHandler.html"
source_sha256: 984af501d58cf37442cf219302227c7de2d06ad22b0f6da4b3ada273a36bd247
---

# [DragAndDrop](DragAndDrop.md).HasHandler

## Declaration

```csharp
public static bool HasHandler(int dropDstId,
Delegate handler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dropDstId | ID of the destination window. |
| handler | The handler of the targeted window. |

### Returns

**bool**
True if the handler is already registered.

### Description

Check if the handler is already registered for the destination window ID.
