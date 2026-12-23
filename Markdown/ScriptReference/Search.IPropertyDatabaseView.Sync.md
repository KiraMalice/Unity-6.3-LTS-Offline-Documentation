---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IPropertyDatabaseView.Sync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IPropertyDatabaseView.Sync.html"
source_sha256: aff153daeb318088a96e555544449e119639995c67d076494ae0df2ddc49c79d
---

# [IPropertyDatabaseView](Search.IPropertyDatabaseView.md).Sync

## Declaration

```csharp
public void Sync();
```

### Description

Synchronizes the views so they have access to the same content.

This flushes the internal filestream of the view, so the data is written on disk and available to the other views. When [PropertyDatabase.GetView](Search.PropertyDatabase.GetView.md) is called with **delayedSync** set to true, the view is only synced when disposed. Otherwise the view is synced each time a store or invalidate happens. This allows you to sync the view whenever you need before disposing it.
