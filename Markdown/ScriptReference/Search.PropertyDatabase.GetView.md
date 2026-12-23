---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabase.GetView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabase.GetView.html"
source_sha256: 76883d77528c64f8346aa7268d9aa3a8f921f4f8c9b7b9f6a31f2b0cf43ea4e9
---

# [PropertyDatabase](Search.PropertyDatabase.md).GetView

## Declaration

```csharp
public Search.IPropertyDatabaseView GetView(bool delayedSync);
```

### Parameters

| Parameter | Description |
| --- | --- |
| delayedSync | Boolean indicating if the sync between views should only happen when the view is disposed, or for every operation. |

### Returns

**IPropertyDatabaseView**
The [PropertyDatabase](Search.PropertyDatabase.md) view.

### Description

Opens a view on the [PropertyDatabase](Search.PropertyDatabase.md).

The view handles all the internal file operations and concurrent accesses. All operations on the [PropertyDatabase](Search.PropertyDatabase.md) create a view, so for performance reasons you should get a view with [PropertyDatabase.GetView](Search.PropertyDatabase.GetView.md) and do all your operations with it.  
  
Additional resources: [IPropertyDatabaseView](Search.IPropertyDatabaseView.md)
