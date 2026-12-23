---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabase-filePath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabase-filePath.html"
source_sha256: 0592a34f299c9c5020f105b2c8a4be47327ee1507eeda74903393f861e00e84e
---

# [PropertyDatabase](Search.PropertyDatabase.md).filePath

## Declaration

```csharp
public string filePath;
```

### Description

The file on which this [PropertyDatabase](Search.PropertyDatabase.md) is opened.

Multiple [PropertyDatabase](Search.PropertyDatabase.md)s can be opened on different files, but only a single [PropertyDatabase](Search.PropertyDatabase.md) can be opened on a single file. You can do concurrent operations on a single instance of a [PropertyDatabase](Search.PropertyDatabase.md), but for performance reasons you should use a view (see [PropertyDatabase.GetView](Search.PropertyDatabase.GetView.md) and [IPropertyDatabaseView](Search.IPropertyDatabaseView.md)).
